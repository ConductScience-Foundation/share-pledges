# SHARE Signal Vocabulary 2.0.0-beta.1

**Status:** validated candidate; not adopted; not live

**Semantic contract:**
[`contracts/share-rubric-2.0.0-beta.1.json`](../contracts/share-rubric-2.0.0-beta.1.json)

**Semantic SHA-256:**
`f0560741d2014d541a6a5f322985613e92b5c997d4128145f64c7b915e9438a8`

The JSON contract is authoritative. This page is a readable index of the exact
signal names and decisions in that contract.

## Scoring contract

- 25 signals: five each in S, H, A, R, and E.
- Each signal is worth four points.
- The denominator is always 25.
- Unsupported and non-evaluable signals score zero; neither shrinks the
  denominator.
- Views, downloads, citations, derivatives, and mentions remain reportable
  outcomes but are outside the SHARE 2.0 score.

## S — Stewardship

| ID | Name | Decision |
|---|---|---|
| S1 | Geographic Context | Geographic or spatial coverage is documented. |
| S2 | Temporal Context | Collection dates, time ranges, or temporal coverage are documented. |
| S3 | Contributor Roles | Contributor roles beyond creator names are documented. |
| S4 | Subject Classification | A controlled-vocabulary subject classification is present. |
| S5 | Ethical Transparency | Ethics, consent, or data-sensitivity information is documented when applicable. |

## H — Harmonization

| ID | Name | Decision |
|---|---|---|
| H1 | Methods Documentation | Methods, protocols, or procedures used to generate the data are documented. |
| H2 | Contributor PID | At least one contributor has a persistent person identifier. |
| H3 | Organization PID | At least one affiliated organization has a persistent organization identifier. |
| H4 | Bibliographic References | Structured bibliographic references or method links are present. |
| H5 | Description Quality | A substantive dataset description is present. |

## A — Access

| ID | Name | Decision |
|---|---|---|
| A1 | Open Access Status | The record declares whether data access is open, embargoed, restricted, or closed. |
| A2 | License Clarity | A machine-readable data license is declared. |
| A3 | License Permissiveness | The declared license permits reuse under an open-data license. |
| A4 | No Embargo | The data are available without an active embargo. |
| A5 | Format Openness | The depositor supplied data in an open, reusable format. |

## R — Reusability

| ID | Name | Decision |
|---|---|---|
| R1 | Documentation Artifact | At least one depositor-visible filename matches README, codebook, data dictionary, user guide, or documentation naming rules. |
| R2 | Analysis Code Shipped | At least one depositor-visible file has a recognized source-code or executable-notebook extension. |
| R3 | Package Manifest | At least one depositor-authored package inventory is present; repository-computed checksums do not count. |
| R4 | Transparent Packaging | At least one depositor-visible file is not an opaque container after stripping pure compression. |
| R5 | Meaningful Filenames | At least one depositor-visible file has a non-generic basename of at least four characters. |

The R IDs are intentionally version-bound. In historical v1 files, `R1`-`R5`
refer to outcome or usage concepts. A consumer must never interpret an R ID
without the pledge's explicit rubric version and semantic hash.

## E — Engagement

| ID | Name | Decision |
|---|---|---|
| E1 | Related Publication | A related article, preprint, or publication is linked. |
| E2 | Related Data | Related datasets, software, or code are linked. |
| E3 | Funding Information | Funding or grant information is documented. |
| E4 | Version Tracking | A version identifier or version-history relationship is present. |
| E5 | Community Standard Compliance | Compliance with a relevant domain or community standard is documented. |
