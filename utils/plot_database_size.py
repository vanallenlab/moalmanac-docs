"""
Plots the number of genomic knowledge statements in moalmanac-db over a year,
by organization, for the annual newsletter.

Each month shows the latest database release as of the end of that month, from
December of the previous year through December of the given year. Releases are
the tags of the form `v.YYYY-MM-DD`; tags with a suffix, such as
`v.2026-08-02.1`, are ignored.

    python utils/plot_database_size.py 2026 docs/assets/news/2026-12-30-newsletter

The chart is written to `db-size.svg` in the output folder.

The releases are read from a moalmanac-db checkout that has its tags, which by
default is the `db` directory next to this repository. Run `git fetch --tags`
there first, or pass another checkout with `--db-path`. The `external/db`
submodule cannot be used, because it is shallow and does not have the tags of
earlier releases.

This needs matplotlib and pandas, which are listed in requirements-dev.txt rather
than requirements.txt because the site build does not use them. Install them once
into the environment that runs this script:

    python -m pip install -r requirements-dev.txt
"""

import argparse
import calendar
import collections
import json
import pathlib
import re
import subprocess

import matplotlib
import matplotlib.pyplot
import pandas

ROOT = pathlib.Path(__file__).resolve().parents[1]

# Organization identifier in moalmanac-db: (label, Tableau10 color)
ORGANIZATIONS = {
    "fda": ("Food and Drug Administration (US)", "#4e79a7"),
    "ema": ("European Medicines Agency", "#f28e2b"),
    "hse": ("Health Service Executive (Ireland)", "#edc948"),
    "hc": ("Health Canada", "#59a14f"),
    "hpra": ("Health Products Regulatory Authority (Ireland)", "#bab0ac"),
}


def count_statements(db_path, release):
    """
    Counts the statements of a database release by organization.

    Args:
        db_path (pathlib.Path): Path to a moalmanac-db checkout.
        release (str): Release tag to read.

    Returns:
        collections.Counter: Number of statements per organization identifier.

    Raises:
        ValueError: If the release has an organization without a label and color.
    """
    statements = json.loads(git(db_path, "show", f"{release}:referenced/statements.json"))
    counts = collections.Counter(organization(statement) for statement in statements)
    unknown = set(counts) - set(ORGANIZATIONS)
    if unknown:
        raise ValueError(f"Add {sorted(unknown)} to ORGANIZATIONS")
    return counts


def git(db_path, *arguments):
    """
    Runs a git command in the moalmanac-db checkout.

    Args:
        db_path (pathlib.Path): Path to a moalmanac-db checkout.
        *arguments (str): Arguments to pass to git.

    Returns:
        str: Standard output of the command.

    Raises:
        subprocess.CalledProcessError: If the command fails.
    """
    command = ["git", "-C", str(db_path), *arguments]
    return subprocess.check_output(command, encoding="utf-8")


def main():
    """
    Reads the arguments, counts the statements of each month, and plots them.
    """
    parser = argparse.ArgumentParser(
        description=__doc__,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("year", type=int, help="year that the newsletter covers")
    parser.add_argument(
        "output_folder", type=pathlib.Path, help="folder to write db-size.svg to"
    )
    parser.add_argument(
        "--db-path",
        type=pathlib.Path,
        default=ROOT.parent / "db",
        help="moalmanac-db checkout with release tags (default: %(default)s)",
    )
    arguments = parser.parse_args()

    releases = monthly_releases(arguments.db_path, arguments.year)
    counts = {
        month: count_statements(arguments.db_path, release)
        for month, release in releases.items()
    }
    data = pandas.DataFrame.from_dict(counts, orient="index")
    data = data.reindex(columns=list(ORGANIZATIONS)).fillna(0).astype(int)
    print(data.assign(total=data.sum(axis=1), release=pandas.Series(releases)))
    plot(data, arguments.year, arguments.output_folder)


def monthly_releases(db_path, year):
    """
    Finds the latest release as of the end of each month.

    Args:
        db_path (pathlib.Path): Path to a moalmanac-db checkout.
        year (int): Year to cover, along with December of the year before.

    Returns:
        dict: Release tag for each month, keyed by `YYYY-MM`. Months after the
            month of the latest release are left out.

    Raises:
        ValueError: If there is no release in the year, or none by the December
            before it.
    """
    tags = git(db_path, "tag", "--list", "v.*").split()
    releases = sorted(t for t in tags if re.fullmatch(r"v\.\d{4}-\d{2}-\d{2}", t))
    if not any(release.startswith(f"v.{year}-") for release in releases):
        raise ValueError(f"No {year} release tags in {db_path}; try git fetch --tags")

    months = [(year - 1, 12)] + [(year, month) for month in range(1, 13)]
    latest = releases[-1][2:9]
    selected = {}
    for y, m in months:
        month = f"{y}-{m:02d}"
        if month > latest:
            break
        end = f"v.{month}-{calendar.monthrange(y, m)[1]}"
        earlier = [release for release in releases if release <= end]
        if not earlier:
            raise ValueError(f"No release tag by the end of {month} in {db_path}")
        selected[month] = earlier[-1]
    return selected


def organization(statement):
    """
    Gets the organization that a statement comes from.

    Args:
        statement (dict): Record from referenced/statements.json.

    Returns:
        str: Organization identifier, such as `fda`.
    """
    identifier = str(statement["id"])
    if identifier.startswith("stmt:"):
        return identifier.split(":")[1]
    # Releases before 2026-08-02 have integer identifiers, so use the document
    document = statement["reportedIn"][0]
    document = document if isinstance(document, str) else document["id"]
    return document.split(":")[1].split(".")[0]


def plot(data, year, output_folder):
    """
    Saves a stacked bar chart of statements per month.

    Args:
        data (pandas.DataFrame): Statement counts, with a row per month and a
            column per organization identifier.
        year (int): Year to name in the title.
        output_folder (pathlib.Path): Folder to write db-size.svg to.
    """
    matplotlib.rcParams["font.family"] = "Arial"
    matplotlib.rcParams["font.size"] = 6
    matplotlib.rcParams["axes.titlesize"] = 7
    matplotlib.rcParams["axes.labelsize"] = 6
    matplotlib.rcParams["legend.fontsize"] = 6
    # Keeps the SVG the same between runs on the same data
    matplotlib.rcParams["svg.hashsalt"] = "db-size"

    mm_to_inch = 1 / 25.4
    figure = matplotlib.pyplot.figure(
        figsize=(190 * mm_to_inch, 120 * mm_to_inch), constrained_layout=True
    )
    ax = figure.add_subplot()
    data.rename(columns={key: value[0] for key, value in ORGANIZATIONS.items()}).plot(
        kind="bar",
        ax=ax,
        color={label: color for label, color in ORGANIZATIONS.values()},
        stacked=True,
        width=0.7,
    )

    totals = data.sum(axis=1)
    for i, (_, row) in enumerate(data.iterrows()):
        bottom = 0
        for value in row:
            # Segments too short to hold a label are left unlabeled
            if value >= totals.max() * 0.03:
                ax.text(
                    i,
                    bottom + value / 2,
                    f"{value:,}",
                    ha="center",
                    va="center",
                    color="white",
                    fontsize=5,
                )
            bottom += value
        ax.text(
            i,
            bottom + totals.max() * 0.007,
            f"{bottom:,}",
            ha="center",
            va="bottom",
            fontsize=5,
        )

    ax.set_title(f"Molecular Oncology Almanac genomic knowledge statements in {year}")
    ax.set_xlabel("Month")
    ax.set_ylabel("Statement count")
    ax.set_ylim([0, totals.max() * 1.3])
    ax.yaxis.grid(True, linestyle="--", linewidth=0.5, color="#d9d9d9")
    ax.set_axisbelow(True)
    for spine in ax.spines.values():
        spine.set_visible(False)
    ax.tick_params(axis="both", which="both", length=0)
    matplotlib.pyplot.setp(ax.get_xticklabels(), rotation=45, ha="right")
    ax.legend(frameon=False, loc="upper left", ncols=2)

    output_folder.mkdir(parents=True, exist_ok=True)
    output = output_folder / "db-size.svg"
    figure.savefig(output, bbox_inches="tight", metadata={"Date": None})
    matplotlib.pyplot.close(figure)
    print(f"Wrote {output}")


if __name__ == "__main__":
    matplotlib.use("Agg")
    main()
