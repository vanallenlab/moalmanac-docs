---
title: 2026 newsletter
date: 2026-12-30
categories:
- Annual newsletters
slug: 2026-12-30-annual-newsletter
---

Happy holidays from the Molecular Oncology Almanac team! Thank you all for the support throughout the year. Much of what we set in motion last year has now launched. Here, we'll share a recap of what we have done and where we are going.

## In this newsletter

- License updates
- Changes to our web presence (new browser, API, and docs)
- Database updates
- Algorithm updates
- What’s next for 2027?

<!-- more -->

## License updates

Our database is [now available under the Creative Commons Attribution 4.0 International License](2026-11-05-license-update.md) (CC BY 4.0). It was previously released under the Open Database License, which required derived databases to be shared under the same license. CC BY 4.0 permits any use, including commercial use, so long as appropriate credit is given. Our software remains licensed under GPL v2.

We also rewrote our [terms of use](../../about/terms-of-use.md), [disclaimer](../../about/disclaimer.md), and [privacy policy](../../about/privacy-policy.md), effective as of October 24, 2026.

## Changes to our web presence

[moalmanac.org](https://moalmanac.org) now [points to our new browser](2026-11-05-new-websites.md) and database schema, a little later than the March date that we had hoped for last year. Since last year, the browser and API have gained search, [a view of contributions](https://moalmanac.org/contributions){:target="_blank"}, and [the display of therapy groups](https://moalmanac.org/therapy-groups){:target="_blank"}, among other improvements, and they now run together on a single host. Our regional instances for [Ireland](https://ie.moalmanac.org) and [Canada](https://ca.moalmanac.org) continue alongside the default browser, all backed by [our API](https://api.moalmanac.org).

We also launched [docs.moalmanac.org](https://docs.moalmanac.org), a single documentation website for the [database](../../database/index.md), [API](../../api/index.md), [browser](../../browser/index.md), and [interpretation algorithm](../../algorithm/index.md). Our news now lives there too, and news.moalmanac.org will be deprecated on December 31st, 2026.

The previous version of our website remains available at [old.moalmanac.org](https://old.moalmanac.org) until it is deprecated on March 31st, 2027.

## Database updates

We managed [6 database releases](../category/database/) in 2026 from 83 merged Pull Requests. Over the year, the number of genomic knowledge statements grew from 1,883 to 2,238, of which 2,160 are active, and the number of indications grew from 837 to 1,034.

| Organization | Statements, end of 2025 | Statements, end of 2026 |
|---|---|---|
| US Food and Drug Administration (FDA) | 674 | 825 |
| European Medicines Agency (EMA) | 507 | 553 |
| Health Service Executive (HSE), Ireland | 349 | 443 |
| Health Canada (HC) | 331 | 394 |
| Health Products Regulatory Authority (HPRA), Ireland | 22 | 23 |
| Total | 1,883 | 2,238 |

![Molecular Oncology Almanac genomic knowledge statements over 2026](../../assets/news/2026-12-30-newsletter/db-size.svg)

The largest change this year was to the structure of the database, which reached version 2.0.0 with [our November release](2026-11-05-database-release.md). Some highlights include:

- Closer alignment with GA4GH's VA-Spec, VRS, and Cat-VRS, with JSON schemas for our records.
- NCI Thesaurus as the primary coding for cancer types, and RxNorm, SNOMED, and OMOP mappings for therapies.
- Each indication now has a status, and [earlier versions of many indications](2026-12-21-database-release.md) are recorded as superseded, so that you can follow how an approval has changed over time.
- A new `requires_biomarker` field, so that approvals that do not require a biomarker can be included for comparison. At this time we are not planning to broadly curate approvals that do not require biomarkers.

## Algorithm updates

Our algorithm received 19 merged pull requests this year, which we will collect into a 0.9.0 release in early 2027. Some highlights include:

- The algorithm can now use our new database, through a converter that lets you choose which regulatory agencies to include. The "FDA-Approved" evidence tier has been renamed to "Regulatory approval" as a result.
- Tumor mutational burden can be provided as an optional input, and mutational signatures are annotated with their proposed etiology.
- Support for Python 3.14 and improved compatibility with Windows.
- We removed the matchmaking module and the simplified input option.
- Testing moved to pytest with updated regression testing, and we fixed several bugs.

## What's next for 2027?

Our focus for early 2027 is to migrate our non-regulatory approval evidence to the new database schema. We will **deprecate old.moalmanac.org and the previous version of the database on March 31st, 2027**. For the algorithm, we plan to follow the 0.9.0 release with a major release that reads the new database schema directly.

In the meantime, we hope that you have had a wonderful holiday season! Thank you for reading and follow us on [Bluesky](https://bsky.app/profile/moalmanac.org) and [LinkedIn](https://www.linkedin.com/company/molecular-oncology-almanac/) to receive more updates from us.
