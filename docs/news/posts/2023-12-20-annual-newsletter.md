---
title: 2023 newsletter
date: 2023-12-20
categories:
- Annual newsletters
slug: 2023-12-20-annual-newsletter
---

Happy holidays from the Molecular Oncology Almanac team!

Thank you all for the support throughout the year! In this first newsletter, we wanted to share a recap of highlights from throughout the year. While we do not yet have a standard operating procedure of how frequently we will share updates through this mailing list, we promise to not spam you.

## In this newsletter

- Database updates
- Algorithm updates
- Changes to our web presence
- MOAlmanac out in the world
- What's next for 2024?
- Precision oncology approvals from the U.S. Food and Drug Administration (FDA) in 2023

<!-- more -->

## Database updates

We managed 8 [database releases](https://github.com/vanallenlab/moalmanac-db/releases) throughout 2023, increasing the number of records within our underlying database from 865 to 945. These primarily came from FDA approvals, a collaboration with the [Count Me In](https://joincountmein.org/) [Osteosarcoma Project](https://osproject.org/) to catalog precision oncology relationships related to osteosarcoma, and revisiting the [National Comprehensive Cancer Network (NCCN) Guidelines](https://www.nccn.org/guidelines/nccn-guidelines) for myelodysplastic syndromes. We've additionally updated all entries related to [COSMIC Mutational Signatures](https://cancer.sanger.ac.uk/signatures/) from version 2 to version 3.4 and added a publication date field for all records in the database.

![Molecular Oncology Almanac database size over 2023](../../assets/news/2023-12-20-newsletter/2023-12-18-moalmanac-retrospective.png)

At the end of this post, we have included a section that summarizes precision oncology FDA approvals from this year that we have cataloged.

## Algorithm updates

The MOAlmanac algorithm received 3 formal releases on GitHub, from 8 different pull requests. You can read about each individual release [on GitHub](https://github.com/vanallenlab/moalmanac/releases) for more details, and here is a brief summary of the changes:

- Updated COSMIC signatures to v3.4, added JSON output of all outputs and metadata ([January 5th, 2024 release](https://github.com/vanallenlab/moalmanac/releases/tag/0.5.0))
- Updated Python support to 3.11 ([April 13th release](https://github.com/vanallenlab/moalmanac/releases))
- We changed the underlying data structure used for the MOAlmanac database within the algorithm to improve parallelization and added a simplified input option ([March 10th release](https://github.com/vanallenlab/moalmanac/releases/tag/0.4.5))

## Changes to our web presence

You may have noticed that [moalmanac.org](https://moalmanac.org/) and [portal.moalmanac.org](https://portal.moalmanac.org/) both received a face lift this summer. We updated both webpages to align with Dana-Farber Cancer Institute's visual identity that they unveiled in [2019](https://www.dana-farber.org/newsroom/news-releases/2019/dana-farber-cancer-institute-and-the-jimmy-fund-debut-new-visual-identity). Previously, we used the same red as Dana-Farber's prior institutional logo, [A70C36](https://www.color-hex.com/color/a70c36).

This summer we also added web analytics to both of our websites using [Plausible](https://plausible.io). We decided to use Plausible due to their commitment to privacy and open-source, two values that our project shares. All web traffic is recorded anonymously without collecting any personal or personally identifiable information and without using cookies. _Plus_, they are GDPR compliant as a result of their privacy measures. You can read more about the company [on their website](https://plausible.io/privacy-focused-web-analytics). If you were wondering, moalmanac.org had 731 unique visitors from 38 different countries since we added analytics, as of 2023-12-20.

We also created a mailing list and news section of our website, and this annual retrospective is the first content to be shared through both channels.

## MOAlmanac out in the world

This year the Molecular Oncology Almanac was presented at two conferences: Cancer Genomics Consortium (CGC) and the American Medical Informatics Association (AMIA). [Brendan Reardon](https://www.linkedin.com/in/brendan-reardon-ba3b7247/) [presented MOAlmanac as a pre-conference workshop](https://docs.google.com/presentation/d/1ZzNnRqi9950Go8Ft1m7gKRM0MbGekYHI1nH1iQLwyxw/edit?usp=sharing) at CGC in August and [Theodore Feldman](https://www.linkedin.com/in/theodore-feldman-05b54a15/) [presented an application of MOAlmanac to veterans with lung and prostate cancer](https://s4.goeshow.com/amia/annual/2023/schedule_at_a_glance.cfm?session_key=B900931E-CBD3-8D45-65DC-92D940BACBE2&session_date=Monday,%20Nov%2013,%202023) at AMIA in November.

## What's next for 2024?

Primarily, we want to continue revisiting clinical guidelines both within the database and algorithm. Some extras to look forward to are:

- Updating our web presence to use subdomains for each service -- e.g., algorithm.moalmanac.org, api.moalmanac.org, and browser.moalmanac.org with moalmanac.org as a landing page.
- Forthcoming database schema revisions to support additional clinical and biological implications
- Designing new interactive reports

So, in the meantime, have a wonderful holiday and watch for more regular updates from us on [Twitter](https://twitter.com/moalmanac)!

## Precision oncology approvals from the U.S. Food and Drug Administration (FDA) in 2023

By our measure, we saw 22 precision oncology approvals or revisions in 2023, which we have abstracted to 46 records in our database. Not all of these indications were added to our database, as we do not capture [wild type](https://www.fda.gov/drugs/resources-information-approved-drugs/fda-approves-fruquintinib-refractory-metastatic-colorectal-cancer) or [internal tandem duplication](https://www.fda.gov/drugs/drug-approvals-and-databases/fda-approves-quizartinib-newly-diagnosed-acute-myeloid-leukemia) relationships - yet! The novel entries that we have cataloged are:

| Biomarker | Therapy | Indication | Database release |
|---|---|---|---|
| AKT somatic variants | Capivasertib in combination with Fulvestrant | Breast cancer | 2023-12-07 |
| PIK3CA somatic variants | Capivasertib in combination with Fulvestrant | Breast cancer | 2023-12-07 |
| PTEN loss of function variants | Capivasertib in combination with Fulvestrant | Breast cancer | 2023-12-07 |
| BCR::ABL1 | Bosutinib | Chronic Myelogenous Leukemia  | 2023-11-09 |
| BRAF p.V600E | Encorafenib in combination with Binimetinib | Non-small cell lung cancer | 2023-11-09 |
| IDH1 p.R132C | Ivosidenib | Myelodysplastic syndromes  | 2023-11-09 |
| IDH1 p.R132H | Ivosidenib | Myelodysplastic syndromes  | 2023-11-09 |
| IDH1 somatic variants | Ivosidenib | Myelodysplastic syndromes  | 2023-11-09 |
| BRCA1 somatic variants | Abiraterone acetate in combination with Niraparib | Metastatic castration-resistant prostate cancer | 2023-09-07 |
| BRCA1 germline variants | Abiraterone acetate in combination with Niraparib | Metastatic castration-resistant prostate cancer | 2023-09-07 |
| BRCA2 somatic variants | Abiraterone acetate in combination with Niraparib | Metastatic castration-resistant prostate cancer | 2023-09-07 |
| BRCA2 germline variants | Abiraterone acetate in combination with Niraparib | Metastatic castration-resistant prostate cancer | 2023-09-07 |
| MSI-High | dostarlimab-gxly in combination with carboplatin and paclitaxel, followed   by single agent dostarlimab-gxly | Endometrial cancer | 2023-09-07 |
| BRCA1 somatic variants | Olaparib in combination with Abiraterone and prednisone or prednisolone | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| BRCA1 germline variants | Olaparib in combination with Abiraterone and prednisone or prednisolone | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| BRCA2 somatic variants | Olaparib in combination with Abiraterone and prednisone or prednisolone | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| BRCA2 germline variants | Olaparib in combination with Abiraterone and prednisone or prednisolone | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| BRCA1 somatic variants | Olaparib | Metastatic pancreatic adenocarcinoma | 2023-07-06 |
| BRCA1 germline variants | Olaparib | Metastatic pancreatic adenocarcinoma | 2023-07-06 |
| BRCA2 somatic variants | Olaparib | Metastatic pancreatic adenocarcinoma | 2023-07-06 |
| BRCA2 germline variants | Olaparib | Metastatic pancreatic adenocarcinoma | 2023-07-06 |
| BRCA1 somatic variants | Olaparib | HER2-negative high risk early breast cancer | 2023-07-06 |
| BRCA1 germline variants | Olaparib | HER2-negative high risk early breast cancer | 2023-07-06 |
| BRCA2 somatic variants | Olaparib | HER2-negative high risk early breast cancer | 2023-07-06 |
| BRCA2 germline variants | Olaparib | HER2-negative high risk early breast cancer | 2023-07-06 |
| ATM somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| ATR somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| BRCA1 somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| BRCA2 somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| CDK12 somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| CHEK2 somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| FANCA somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| MLH1 somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| MRE11A somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| NBN somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| PALB2 somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| RAD51C somatic variants | Talazoparib in combination with Enzalutamide | Metastatic castration-resistant prostate cancer | 2023-07-06 |
| BRAF p.V600E | Dabrafenib in combination with Trametinib | Low-grade glioma | 2023-04-06 |
| ERBB2 copy number amplifications | Trastuzumab in combination with Tucatinib | Colorectal cancer | 2023-02-02 |
| ESR1 somatic variants | Elacestrant | Breast cancer | 2023-02-02 |
| IDH1 p.R132C | Olutasidenib | Acute myeloid leukemia | 2023-01-05 |
| IDH1 p.R132G | Olutasidenib | Acute myeloid leukemia | 2023-01-05 |
| IDH1 p.R132H | Olutasidenib | Acute myeloid leukemia | 2023-01-05 |
| IDH1 p.R132L | Olutasidenib | Acute myeloid leukemia | 2023-01-05 |
| IDH1 p.R132S | Olutasidenib | Acute myeloid leukemia | 2023-01-05 |
| KRAS p.G12C | Adagrasib | Non-small cell lung cancer | 2023-01-05 |

Pralsetinib's drug label also saw changes this summer. The indication for _RET_ somatic variants in medullary thyroid cancer was voluntarily [withdrawn by Genentech](https://www.gene.com/media/statements/ps_062923) in June and _RET_ fusions for patients with non-small cell lung cancer received [regular approval in August](https://www.fda.gov/drugs/drug-approvals-and-databases/fda-approves-pralsetinib-non-small-cell-lung-cancer-ret-gene-fusions).

We'll see what 2024 holds!
