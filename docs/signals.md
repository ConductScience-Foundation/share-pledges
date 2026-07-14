# SHARE Universal Signal Vocabulary

> **Historical SHARE 1.x document.** This vocabulary describes the existing v1
> pledge artifacts and is preserved for provenance. It is not the SHARE 2.0
> vocabulary. For the validated 2.0 beta candidate, use
> [`signals-2.0.0-beta.1.md`](signals-2.0.0-beta.1.md) together with the exact
> semantic contract. Never translate the reused `R1`-`R5` identifiers without
> an explicit rubric version.

## Derived from FAIR Principles

| FAIR Principle | Maps to SHARE Bucket |
|----------------|---------------------|
| **F**indable | S (Stewardship) — metadata richness for discovery |
| **A**ccessible | A (Access) — access conditions and protocols |
| **I**nteroperable | H (Harmonization) — standards, PIDs, vocabularies |
| **R**eusable | E (Engagement) + R (Reuse) — provenance, licensing, usage |

## S - Stewardship (5 signals, 0-20 points)

Measures ethical and contextual metadata quality.

| Signal ID | Name | Definition | Scoring |
|-----------|------|------------|---------|
| `S1` | Geographic/Spatial | Geographic/location metadata (coordinates, place names, bounding boxes) | 4 pts if present |
| `S2` | Temporal Context | Temporal metadata beyond publication date (collection dates, time ranges) | 4 pts if present |
| `S3` | Contributor Roles | Non-author contributors with defined roles (editors, curators, supervisors) | 4 pts if present |
| `S4` | Subject Classification | Controlled vocabulary subject terms (MeSH, DDC, OECD FOS) | 4 pts if present |
| `S5` | Ethical Statement | Human subjects, ethics, consent, or data sensitivity statements | 4 pts if present |

**Formula**: `S = 20 x (signals_present / 5)`

## H - Harmonization (5 signals, 0-20 points)

Measures documentation and standards compliance.

| Signal ID | Name | Definition | Scoring |
|-----------|------|------------|---------|
| `H1` | Methods Documentation | Methods, protocols, or procedures used to generate data | 4 pts if present |
| `H2` | Contributor PID | Persistent identifier (ORCID) for any contributor | 4 pts if present |
| `H3` | Organization PID | Persistent identifier (ROR, ISNI) for affiliated organizations | 4 pts if present |
| `H4` | Bibliographic References | Structured references to cited works | 4 pts if present |
| `H5` | Description Quality | Substantive description/abstract beyond minimal placeholder (>100 chars) | 4 pts if present |

**Formula**: `H = 20 x (signals_present / 5)`

## A - Access (4 signals, value-weighted, 0-20 points)

Measures licensing clarity and availability. Uses value-weighted scoring because access is a gradient (open > embargoed > restricted), not binary.

| Signal ID | Name | Definition | Scoring |
|-----------|------|------------|---------|
| `A1` | Open Access | Data openly accessible without authentication | 8 pts (open), 4 pts (embargoed), 0 (restricted) |
| `A2` | License Clarity | Clear, machine-readable license specified | 4 pts if present |
| `A3` | License Permissive | License allows derivatives and commercial use (CC0, CC-BY, MIT) | 4 pts if permissive |
| `A4` | No Embargo | Data immediately available, no embargo period | 4 pts if no embargo |

**Formula**: `A = A1 + A2 + A3 + A4` (max 20)

## R - Reuse (1 composite signal, log-scaled, 0-20 points)

Outcome measure tracking downstream impact. Single composite because individual reuse signals (views, downloads, citations) are highly collinear.

| Signal ID | Name | Definition | Scoring |
|-----------|------|------------|---------|
| `R1` | Usage Metrics | Views + downloads + citations | Log-scaled |

**Formula**: `R = 20 x log10(sum + 1) / log10(max + 1)`

> **Note**: During validation, R is excluded from the predictor when testing whether deposit-time signals predict citation outcomes. This avoids circularity. The S-Index and all public SHARE scores use the full 0-100 range including R.

## E - Engagement (5 signals, 0-20 points)

Measures ecosystem connections and scholarly context.

| Signal ID | Name | Definition | Scoring |
|-----------|------|------------|---------|
| `E1` | Related Publication | Link to associated article, preprint, or publication | 4 pts if present |
| `E2` | Related Data | Link to related datasets, software, or code | 4 pts if present |
| `E3` | Funding Info | Funder and grant information | 4 pts if present |
| `E4` | Version Tracking | Human-readable version identifier | 4 pts if present |
| `E5` | Publication Context | Journal, conference, or venue information | 4 pts if present |

**Formula**: `E = 20 x (signals_present / 5)`

## Total SHARE Score

`SHARE = S + H + A + R + E` (range: 0-100)
