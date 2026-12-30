"""
Saves an image of a news post's preview, for sharing the post on LinkedIn.

The preview is the post's excerpt as it appears on the News page: its date,
categories, and reading time, its title, and the text above the
`<!-- more -->` marker. Links on their own line, such as "View on GitHub", and
the "Continue reading" link are left out, since they cannot be clicked in an
image. The excerpt is centered on a white 1080 x 1350 (4:5 portrait) canvas and
scaled to fill it: down if it would not otherwise fit, or up to `--max-zoom` if
it is short.

The site is built first so that the image reflects the current content, and the
images are written to social/, which is ignored by git:

    python utils/screenshot_post_preview.py 2026-12-21-database-release
    python utils/screenshot_post_preview.py docs/news/posts/2026-12-21-database-release.md

Posts can be given by slug or by path, and several can be given at once. Use
`--no-build` to reuse the existing site/ directory.

This needs Playwright, which is listed in requirements-dev.txt rather than
requirements.txt because the site build does not use it, and its Chromium
browser, which pip does not install. Install them once into the same environment
as zensical:

    python -m pip install -r requirements-dev.txt
    python -m playwright install chromium
"""

import argparse
import contextlib
import functools
import http.server
import pathlib
import re
import subprocess
import sys
import threading

import playwright.sync_api

REPOSITORY_ROOT = pathlib.Path(__file__).resolve().parents[1]
SITE_DIRECTORY = REPOSITORY_ROOT / "site"
NEWS_DIRECTORY = SITE_DIRECTORY / "news"
OUTPUT_DIRECTORY = REPOSITORY_ROOT / "social"

# Isolates the post's excerpt on the page, removes its standalone links, and
# scales it to fill the padded canvas. Returns false if the excerpt is not
# on the page.
FRAME_EXCERPT_SCRIPT = """
([slug, padding, maxZoom]) => {
  const article = [...document.querySelectorAll("article.md-post--excerpt")].find(element => {
    const link = element.querySelector(".md-post__content h2 a");
    return link && link.getAttribute("href").endsWith(slug + "/");
  });
  if (!article) {
    return false;
  }

  article.querySelectorAll("nav.md-post__action").forEach(element => element.remove());
  article.querySelectorAll(".md-post__content > p").forEach(paragraph => {
    const children = [...paragraph.childNodes].filter(
      node => !(node.nodeType === Node.TEXT_NODE && !node.textContent.trim())
    );
    if (children.length === 1 && children[0].nodeName === "A") {
      paragraph.remove();
    }
  });

  // Keep dates such as 2026-11-13 from breaking across lines at a hyphen.
  const walker = document.createTreeWalker(article.querySelector(".md-post__content"), NodeFilter.SHOW_TEXT);
  const textNodes = [];
  while (walker.nextNode()) {
    textNodes.push(walker.currentNode);
  }
  for (const node of textNodes) {
    const parts = node.textContent.split(/(\\d{4}-\\d{2}-\\d{2})/);
    if (parts.length === 1) {
      continue;
    }
    const replacement = document.createDocumentFragment();
    parts.forEach((part, index) => {
      if (index % 2 === 1) {
        const span = document.createElement("span");
        span.style.whiteSpace = "nowrap";
        span.textContent = part;
        replacement.appendChild(span);
      } else if (part) {
        replacement.appendChild(document.createTextNode(part));
      }
    });
    node.replaceWith(replacement);
  }

  const frame = document.createElement("div");
  frame.style.cssText = `
    box-sizing: border-box;
    width: 100vw;
    height: 100vh;
    padding: ${padding}px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    overflow: hidden;
    background: #ffffff;
  `;
  article.style.margin = "0";
  frame.appendChild(article);
  document.body.replaceChildren(frame);
  document.body.style.margin = "0";
  document.body.style.background = "#ffffff";

  // Zoom reflows the text, so search for the largest zoom, up to maxZoom, at
  // which the excerpt fits.
  const available = window.innerHeight - 2 * padding;
  const fits = zoom => {
    article.style.zoom = zoom;
    return article.getBoundingClientRect().height <= available;
  };
  let low = 0.2;
  let high = maxZoom;
  if (fits(high)) {
    low = high;
  }
  for (let iteration = 0; iteration < 16 && low < high; iteration++) {
    const zoom = (low + high) / 2;
    if (fits(zoom)) {
      low = zoom;
    } else {
      high = zoom;
    }
  }
  article.style.zoom = low;
  return true;
}
"""


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    """Serves files from the site directory without logging each request."""

    def log_message(self, format, *args):
        """Discards the request log message."""


def build_site():
    """Builds the site with zensical from the same environment as this script.

    Raises:
        subprocess.CalledProcessError: If the build fails.
    """
    zensical = pathlib.Path(sys.executable).parent / "zensical"
    subprocess.run([str(zensical), "build"], cwd=REPOSITORY_ROOT, check=True)


def find_listing_page(slug):
    """Finds the News listing page that holds a post's excerpt.

    Args:
        slug (str): The post's slug.

    Returns:
        pathlib.Path: The listing page's path, relative to the site directory.

    Raises:
        LookupError: If no listing page links to the post.
    """
    pages = [NEWS_DIRECTORY / "index.html"]
    pages += sorted(
        (NEWS_DIRECTORY / "page").glob("*/index.html"),
        key=lambda path: int(path.parent.name),
    )
    pattern = re.compile(r'class="toclink" href="[^"]*' + re.escape(slug) + r'/"')
    for page in pages:
        if page.exists() and pattern.search(page.read_text(encoding="utf-8")):
            return page.relative_to(SITE_DIRECTORY)
    raise LookupError(f"No excerpt for '{slug}' on the News pages in {SITE_DIRECTORY}.")


def parse_arguments():
    """Parses the command line arguments.

    Returns:
        argparse.Namespace: The parsed arguments.
    """
    parser = argparse.ArgumentParser(description=__doc__.strip().splitlines()[0])
    parser.add_argument("posts", nargs="+", help="post slugs or paths to post Markdown files")
    parser.add_argument("--no-build", action="store_true", help="use the existing site/ directory")
    parser.add_argument("--output-dir", type=pathlib.Path, default=OUTPUT_DIRECTORY, help="where to write the images")
    parser.add_argument("--width", type=int, default=1080, help="image width in pixels")
    parser.add_argument("--height", type=int, default=1350, help="image height in pixels")
    parser.add_argument("--scale", type=float, default=1.5, help="device pixels per CSS pixel")
    parser.add_argument("--padding", type=int, default=48, help="canvas padding in CSS pixels")
    parser.add_argument("--max-zoom", type=float, default=1.4, help="largest factor to enlarge short excerpts by")
    return parser.parse_args()


def resolve_slug(post):
    """Gets a post's slug from its slug or the path to its Markdown file.

    Args:
        post (str): A post slug, or a path to a post's Markdown file.

    Returns:
        str: The post's slug, from its front matter if it has one and otherwise
            from its file name.
    """
    path = pathlib.Path(post)
    if path.suffix != ".md":
        return post
    match = re.search(r"^slug:\s*(\S+)\s*$", path.read_text(encoding="utf-8"), re.MULTILINE)
    return match.group(1) if match else path.stem


@contextlib.contextmanager
def serve_site():
    """Serves the site directory on a free localhost port.

    Yields:
        str: The base URL of the server.
    """
    handler = functools.partial(QuietHandler, directory=str(SITE_DIRECTORY))
    server = http.server.ThreadingHTTPServer(("127.0.0.1", 0), handler)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()


def main():
    """Builds the site, if requested, and saves a preview image for each post."""
    arguments = parse_arguments()
    slugs = [resolve_slug(post) for post in arguments.posts]

    if not arguments.no_build:
        build_site()
    arguments.output_dir.mkdir(parents=True, exist_ok=True)

    viewport = {
        "width": round(arguments.width / arguments.scale),
        "height": round(arguments.height / arguments.scale),
    }
    with serve_site() as base_url, playwright.sync_api.sync_playwright() as driver:
        browser = driver.chromium.launch()
        page = browser.new_page(viewport=viewport, device_scale_factor=arguments.scale)
        for slug in slugs:
            listing_page = find_listing_page(slug)
            page.goto(f"{base_url}/{listing_page.as_posix()}", wait_until="networkidle")
            page.evaluate("document.fonts.ready")
            frame_arguments = [slug, arguments.padding, arguments.max_zoom]
            if not page.evaluate(FRAME_EXCERPT_SCRIPT, frame_arguments):
                raise LookupError(f"No excerpt for '{slug}' on {listing_page}.")
            output_path = arguments.output_dir / f"{slug}-linkedin.png"
            page.screenshot(path=output_path)
            print(f"Wrote {output_path}")
        browser.close()


if __name__ == "__main__":
    main()
