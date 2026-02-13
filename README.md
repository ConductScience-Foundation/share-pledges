# SHARE Score Pledge Registry

An open registry of repository pledge files for the [SHARE Score](https://sharescore.org) framework.

## What is a SHARE Pledge?

A **pledge** is a JSON file that maps a repository's native metadata fields to the [25 universal SHARE signals](docs/signals.md). Any data repository can create a pledge to enable SHARE scoring of its datasets — no approval, fees, or schema changes required.

## Current Pledges

| Repository | Records Scored | Avg SHARE | Signals | Pledge |
|-----------|---------------|-----------|---------|--------|
| [OpenAIRE](https://explore.openaire.eu) | 73,442,068 | 53.8 | 14/25 | [openaire.json](pledges/openaire.json) |
| [Zenodo](https://zenodo.org) | 1,287,450 | 44.1 | 21/25 | [zenodo.json](pledges/zenodo.json) |
| [SRA](https://www.ncbi.nlm.nih.gov/sra) | 644,492 | 84.7 | 11/25 | [sra.json](pledges/sra.json) |
| [ClinicalTrials.gov](https://clinicaltrials.gov) | 570,636 | 50.3 | 19/25 | [clinicaltrials.json](pledges/clinicaltrials.json) |
| [GEO](https://www.ncbi.nlm.nih.gov/geo) | 273,676 | 73.5 | 12/25 | [geo.json](pledges/geo.json) |
| [Dryad](https://datadryad.org) | 108,768 | 45.2 | 13/25 | [dryad.json](pledges/dryad.json) |
| [EDI](https://edirepository.org) | 46,710 | 56.2 | 15/25 | [edi.json](pledges/edi.json) |
| [NASA](https://data.nasa.gov) | 27,051 | 28.6 | 9/25 | [nasa.json](pledges/nasa.json) |
| [OpenNeuro](https://openneuro.org) | 1,873 | 49.5 | 14/25 | [openneuro.json](pledges/openneuro.json) |

**Total: 76.4M+ datasets scored across 9 repositories**

## How to Add Your Repository

1. **Download** the [pledge template](examples/template.json)
2. **Map** your repository's metadata fields to SHARE signals
3. **Submit** a pull request adding your pledge to `pledges/`
4. **Done** — the scoring engine automatically includes your repository

See [CONTRIBUTING.md](CONTRIBUTING.md) for detailed instructions.

## SHARE Signal Framework

The SHARE Score evaluates datasets across 5 dimensions (0-20 points each, total 0-100):

| Bucket | Name | What It Measures | Signals |
|--------|------|-----------------|---------|
| **S** | Stewardship | Ethical/contextual metadata (consent, geography, temporal) | 5 |
| **H** | Harmonization | Standards compliance (ORCID, ROR, methods, description) | 5 |
| **A** | Access | Licensing clarity (open access, license, embargo) | 4 (value-weighted) |
| **R** | Reuse | Downstream impact (citations, downloads, derivatives) | 1 (log-scaled) |
| **E** | Engagement | Ecosystem connections (publications, grants, related data) | 5 |

See [docs/signals.md](docs/signals.md) for the complete signal vocabulary.

## Researcher Metrics

- **S-Index**: max(k) where a researcher has k datasets each scoring >= k (H-index analogy)
- **S-Impact**: max(k) where a researcher has k datasets each with >= k citations

Look up any researcher at [sharescore.org](https://sharescore.org).

## Links

- **Live Platform**: [sharescore.org](https://sharescore.org)
- **Signal Framework**: [docs/signals.md](docs/signals.md)
- **Schema**: [schema/pledge-v1.json](schema/pledge-v1.json)
- **ConductScience Foundation**: [conductscience.org](https://conductscience.org)

## License

MIT License. Pledge files are public domain (CC0).
