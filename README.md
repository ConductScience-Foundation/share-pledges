# SHARE Score Pledge Registry

An open registry of repository pledge files for the [SHARE Score](https://sharescore.org) framework.

## What is a SHARE Pledge?

A **pledge** is a JSON file that maps a repository's native metadata fields to the [25 universal SHARE signals](docs/signals.md). Any data repository can create a pledge to enable SHARE scoring of its datasets — no approval, fees, or schema changes required.

## Current Pledges

| Repository | Records Scored | Avg SHARE | Max SHARE | Pledge |
|-----------|---------------|-----------|-----------|--------|
| [Zenodo](https://zenodo.org) | 1,328,100 | 33.7 | 92 | [zenodo.json](pledges/zenodo.json) |
| [Dryad](https://datadryad.org) | 68,184 | 44.6 | 72 | [dryad.json](pledges/dryad.json) |
| [OpenAIRE](https://explore.openaire.eu) | 73,443,566 | 53.8 | 80 | [openaire.json](pledges/openaire.json) |
| [OpenNeuro](https://openneuro.org) | 375 | 56.3 | 80 | [openneuro.json](pledges/openneuro.json) |
| [SRA](https://www.ncbi.nlm.nih.gov/sra) | 40,483,399 | 98.0 | 100 | [sra.json](pledges/sra.json) |

**Total: 115M+ datasets scored across 5 repositories**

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
