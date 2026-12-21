<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/banner-light.svg">
    <img alt="SHARE Pledge Registry: Open Scientific Repository Capability Mappings" src="assets/banner-light.svg" width="100%">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/ConductScience-Foundation/share-pledges/actions/workflows/ci.yml"><img alt="CI Status" src="https://github.com/ConductScience-Foundation/share-pledges/actions/workflows/ci.yml/badge.svg"></a>
  <img alt="Registry 0.8.0" src="https://img.shields.io/badge/registry-0.8.0-059669?labelColor=0F172A">
  <img alt="Rubric 2.0.0-beta.2" src="https://img.shields.io/badge/rubric-2.0.0--beta.2-1E42A8?labelColor=0F172A">
  <img alt="Repositories 11" src="https://img.shields.io/badge/repositories-11-D97706?labelColor=0F172A">
  <img alt="License MIT / CC0" src="https://img.shields.io/badge/license-MIT%20%2F%20CC0-0F172A?labelColor=0F172A">
</p>

# SHARE Pledge Registry

> **Open, commit-pinned capability registry mapping all 25 SHARE 2.0 signals across 11 major scientific data repositories (`76,402,788` records), plus named collection and candidate pledges.** Zero external dependencies, SHA-256 verified contracts, MIT software, and CC0 public-domain pledge files.

Built by **[Shuhan He](https://github.com/ShuhanCS)** (`https://github.com/ShuhanCS`) and **[ConductScience](https://conductscience.com)** (`https://conductscience.com`), published through **[ConductScience Foundation](https://github.com/ConductScience-Foundation)** (`https://conductsciencefoundation.org`). Live 6-layer metascoring and SHARE 2.0 (`CS-STD-002`) evaluation hub: **https://conductscience.org/metrics** (frozen archive: **https://sharescore.org**).

<p align="center">
  <sub>ATTRIBUTED TO &amp; SUPPORTED BY</sub>
  <br/><br/>
  <a href="https://conductscience.com"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/cs-badge-dark.svg"><img alt="ConductScience" src="assets/cs-badge-light.svg" height="38" align="middle"></picture></a>
  &nbsp;&nbsp;&nbsp;
  <a href="https://github.com/ShuhanCS"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/shuhancs-badge-dark.svg"><img alt="Shuhan He (@ShuhanCS)" src="assets/shuhancs-badge-light.svg" height="38" align="middle"></picture></a>
</p>

---

## Repository Coverage at a Glance (`2.0.0-beta.2`)

Version `0.8.0` adds a strict, operator-authored candidate pledge and evidence fixture projection for **ConductScience Data** (`https://conductscience.org/data`, DataCite DOI prefix `10.55157/csd.*`) at `candidates/conductscience-data/pledge.json`, with machine-readable conflict-of-interest disclosure and pointers to live 6-layer dataset metascoring on `https://conductscience.org/metrics`. Candidate evidence stays separate from the frozen 11-repository baseline.

Version `0.7.0` adds the first named collection pledge while preserving the SHARE `2.0.0-beta.2` repository pledges from `0.6.0`. The collection pledge maps the complete 450-record public CCDI Data Catalog at `pledges/collections/ccdi-data-catalog.json`. It stays separate from the frozen 11-repository global score release and has a fixed-denominator evidence ceiling of 20 out of 100.

Version `0.6.0` publishes SHARE `2.0.0-beta.2` repository pledges for the medium-broad compatibility policy used by ShareScore score release `0.4.0`. Repositories can satisfy a signal through approved equivalent evidence forms, while the fixed 25-signal score math and evidence receipt requirements remain unchanged.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/repository-coverage-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/repository-coverage-light.svg">
    <img alt="SHARE 2.0.0-beta.2 Repository Capability Ceilings Across 11 Repositories" src="assets/repository-coverage-light.svg" width="100%">
  </picture>
</p>

> **Release boundary:** These files are community or operator assessments of the executable SHARE 2.0 adapter, not third-party repository certifications. A repository capability says that its native harvest exposes enough evidence to evaluate a signal. The corresponding record still earns points only when its own evidence passes the commit-pinned scorer and emits the required `beta.2` evidence sidecar receipt.

---

## ConductScience Data Candidate & Conflict-of-Interest Disclosure

ConductScience Data (`https://conductscience.org/data`, DataCite DOI prefix `10.55157/csd.*`) is registered as an operator-authored candidate under [`candidates/conductscience-data/pledge.json`](candidates/conductscience-data/pledge.json) and [`candidates/conductscience-data/fixture.json`](candidates/conductscience-data/fixture.json).

- **Immutable adapter provenance:** Binds the ShareScore public-record adapter mapping and expected snapshot fixture to commit `4d207d5afdcabc46c71c4e338573727c0032bbc6` with raw and canonical SHA-256 digests, partitioning all 25 SHARE signals into 12 candidate-evidence surfaces (`H5`, `A1` through `A5`, `R1` through `R5`, `E4`) and 13 missing-evidence surfaces without assigning terminal points inside the candidate file.
- **Explicit conflict-of-interest disclosure:** ConductScience operates ConductScience Data (`https://conductscience.org/data`, prefix `10.55157/csd.*`), ShareScore (`https://sharescore.org`), and ConductScience.org Metrics (`https://conductscience.org/metrics`), while ConductScience Foundation (`https://conductsciencefoundation.org`) publishes this pledge registry. Every `10.55157` candidate artifact and live metascore receipt identifies itself as operator-authored rather than an independent third-party rating, and records that SHARE 2.0 (`CS-STD-002`) evaluates data-sharing quality and reuse-readiness rather than scientific correctness.
- **Live metascoring & receipt verification:** Interactive 6-layer dataset/code/paper metascoring, SHARE 2.0 (`CS-STD-002`) evaluation, S-Index calculators, and 2026 NIH DMS readiness checks run at https://conductscience.org/metrics.
- **Baseline isolation:** Registry `0.6.0`'s frozen 11-repository, `76,402,788`-record production universe and registry `0.7.0`'s 450-record CCDI Data Catalog collection pledge remain unchanged. Because `ShuhanCS/sharescore` is private on GitHub, commit-pinned source URLs are recorded as `private` maintainer provenance alongside the pending unauthenticated contract mirror under `https://sharescore.org/contracts/conductscience-data/`.

---

## Versioned Artifacts

| Artifact | Version | Purpose |
| --- | ---: | --- |
| Registry | `0.8.0` | Adds the ConductScience Data candidate pledge and COI disclosure atop `0.7.0` |
| Collection pledge (CCDI) | `1.0.0` | Community-assessed 450-record CCDI Data Catalog pledge (`0.7.0`) |
| Production pledge set | `0.6.0` | Beta.2 compatibility mappings for score release `0.4.0` |
| SHARE rubric | `2.0.0-beta.2` | Medium-broad 25-signal semantic contract (`CS-STD-002`) |
| Interpretability map | `1.0.0` | Approved evidence forms for beta.2 `anyOf` equivalence |
| Rich policy contract | `2.0.0` | Repository field/form policy and terminal partitions |
| Production adapter | `0.6.0` | Compatibility scorer implementation version |
| Rich fixture schema | `1.0.0` | Repository capability projection format |
| Candidate pledge schema | `1.0.0` | Strict pre-production identity, evidence, COI disclosure, and admission gate |
| Historical pledge schema | `v1` | Preserved SHARE 1.x format |

- Beta.2 rubric contract: [`contracts/share-rubric-2.0.0-beta.2.json`](contracts/share-rubric-2.0.0-beta.2.json)
- Beta.2 interpretability map: [`contracts/share2-interpretability-map-1.0.0.json`](contracts/share2-interpretability-map-1.0.0.json)
- Beta.2 policy contract: [`contracts/rich-reharvest-policies-2.0.0.json`](contracts/rich-reharvest-policies-2.0.0.json)
- Beta.2 pledge schema: [`schema/pledge-v2.0.0-beta.2.json`](schema/pledge-v2.0.0-beta.2.json)
- Beta.2 pledges: [`pledges/v2.0.0-beta.2/`](pledges/v2.0.0-beta.2/)
- Beta.2 capability projections: [`fixtures/v2.0.0-beta.2/`](fixtures/v2.0.0-beta.2/)
- Beta.2 migration inventory: [`migration/share-2.0.0-beta.2-status.json`](migration/share-2.0.0-beta.2-status.json)
- Beta.2 deterministic builder: [`scripts/build_beta2_compatibility_pledges.py`](scripts/build_beta2_compatibility_pledges.py)
- CCDI Data Catalog collection pledge: [`pledges/collections/ccdi-data-catalog.json`](pledges/collections/ccdi-data-catalog.json)
- ConductScience Data candidate pledge: [`candidates/conductscience-data/pledge.json`](candidates/conductscience-data/pledge.json)
- ConductScience Data candidate fixture: [`candidates/conductscience-data/fixture.json`](candidates/conductscience-data/fixture.json)
- Candidate pledge schema: [`schema/candidate-pledge-1.0.0.json`](schema/candidate-pledge-1.0.0.json)
- Candidate fixture schema: [`schema/candidate-evidence-fixture-1.0.0.json`](schema/candidate-evidence-fixture-1.0.0.json)
- Candidate deterministic builder: [`scripts/build_conductscience_data_candidate.py`](scripts/build_conductscience_data_candidate.py)
- Beta.1 rubric contract: [`contracts/share-rubric-2.0.0-beta.1.json`](contracts/share-rubric-2.0.0-beta.1.json)
- Beta.1 pledge schema: [`schema/pledge-v2.0.0-beta.1.json`](schema/pledge-v2.0.0-beta.1.json)
- Rich capability schema: [`schema/rich-reharvest-mapping-fixture-v1.json`](schema/rich-reharvest-mapping-fixture-v1.json)
- Adapter contract: [`docs/adapter-contract-2.0.0-beta.1.md`](docs/adapter-contract-2.0.0-beta.1.md)
- Beta.1 native pledges: [`pledges/v2.0.0-beta.1/`](pledges/v2.0.0-beta.1/)
- Beta.1 capability projections: [`fixtures/v2.0.0-beta.1/`](fixtures/v2.0.0-beta.1/)
- Beta.1 migration inventory: [`migration/share-2.0.0-beta.1-status.json`](migration/share-2.0.0-beta.1-status.json)
- Beta.1 deterministic builder: [`scripts/build_native_pledges.py`](scripts/build_native_pledges.py)

The beta.2 semantic contract SHA-256 is `18a7ad85ce8e31cee4d5a9d1b8149bb3a41eea6c82e60eb3cf9cc5a0cd156779`.  
The beta.2 semantic policy SHA-256 is `d561b7e0eaa1f31d1ea624334731f6dedb16b5bd0a0a6cb75d2d32388079824f`.

---

## Beta.2 Compatibility Matrix

All eleven repository labels in the frozen `76,402,788`-record production universe have an explicit terminal mapping for each of the 25 signals. Unsupported and not-evaluable signals score zero; the denominator remains 25.

| Repository | Supported signal count | Ceiling | Not evaluable |
| --- | ---: | ---: | --- |
| ClinicalTrials.gov | 10 | 40 | None |
| Dryad | 18 | 72 | S3 |
| EDI | 22 | 88 | None |
| Figshare | 0 | 0 | None |
| GEO | 11 | 44 | S2 |
| NASA | 12 | 48 | None |
| OpenAIRE | 5 | 20 | S1, S3, H5, E4 |
| OpenNeuro | 17 | 68 | None |
| OSF | 20 | 80 | None |
| SRA | 7 | 28 | None |
| Zenodo | 19 | 76 | S3, E1 |

The beta.2 registry contains `141` supported signal instances, `8` not-evaluable instances, and `126` unsupported instances. `R` signals are supported only where the policy has a source-backed file, archive-member, wiki, or linked-code surface. Figshare remains zero-ceiling unsupported until an approved rich policy is available.

---

## Evidence & Execution Semantics

The beta.2 capability matrix is a direct projection of the rich policy contract at `share-implementation` commit `265c49d3a9d6a991a78b219fe482b0b4c0448e29`. The builder stores only stable, commit-pinned or release-tagged HTTPS evidence. It does not read local harvest databases or machine-specific paths.

The fixture JSON files are repository capability projections, not synthetic records and not positive attestations. Each fixture records the production record count, captured signal IDs, exact terminal sets, field evaluation semantics, and native-membership miss count.

- `supported` means the native mapping can evaluate the signal through one or more approved beta.2 evidence forms. An observed absence is a valid negative result when the scorer completely inspected the source. A null or unavailable source field remains `source_missing` where the policy defines that boundary.
- `not_evaluable` is reserved for a captured surface whose provenance or meaning cannot establish the SHARE signal.

The historical OpenAIRE adapter `1.1.0` normalized-snapshot receipt remains at [`receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json`](receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json). It is retained for audit history and is not an executable dependency of the native `2.0.0` adapter.

---

## Updating or Submitting a Repository Pledge

Repository maintainers can open a **Repository Pledge Submission** issue (https://github.com/ConductScience-Foundation/share-pledges/issues/new/choose) or submit a pull request:

1. Update the vendored beta.2 contracts from a commit-pinned `share-implementation` release.
2. Keep the rubric version and semantic hashes unchanged unless a separate rubric release is approved.
3. Run `python scripts/build_beta2_compatibility_pledges.py` (and `python scripts/build_conductscience_data_candidate.py --check` when modifying candidate artifacts) to regenerate or verify fixtures, mappings, canonical digests, ceilings, schema, and migration notes.
4. Confirm every URL is immutable or official, every mapping has a terminal state, every supported mapping declares approved form IDs, and no local path or mutable branch reference was introduced.
5. Run the full dependency-free test suite:

```bash
python -m unittest discover -s tests -v
```

---

## Full URLs & Ecosystem Links

- ConductScience.org Metrics (6-layer metascoring & SHARE 2.0 hub): https://conductscience.org/metrics
- ConductScience Data (`10.55157/csd.*` open repository): https://conductscience.org/data
- ConductScience Open Standards (`CS-STD-002`): https://conductscience.org/standards
- SHARE Framework (Python scorer): https://github.com/ConductScience-Foundation/share-framework
- SHARE Implementation (pipeline & validation): https://github.com/ConductScience-Foundation/share-implementation
- SHARE Pledge Registry (this repo): https://github.com/ConductScience-Foundation/share-pledges
- Versioned ConductScience Data candidate pledge (`v0.8.0`): https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.8.0/candidates/conductscience-data/pledge.json
- Versioned ConductScience Data candidate fixture (`v0.8.0`): https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.8.0/candidates/conductscience-data/fixture.json
- Versioned CCDI Data Catalog collection pledge (`v0.7.0`): https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.7.0/pledges/collections/ccdi-data-catalog.json
- Authenticated ConductScience Data adapter mapping source: https://raw.githubusercontent.com/ShuhanCS/sharescore/4d207d5afdcabc46c71c4e338573727c0032bbc6/integrations/conductscience-data/mappings/conductscience-data-public-record-1.0.0.json
- Planned public contract mirror: https://sharescore.org/contracts/conductscience-data/
- SHARE implementation beta.2 source: https://github.com/ConductScience-Foundation/share-implementation/tree/265c49d3a9d6a991a78b219fe482b0b4c0448e29
- Commit-pinned beta.2 policy: https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/265c49d3a9d6a991a78b219fe482b0b4c0448e29/contracts/rich-reharvest-policies-2.0.0.json
- Commit-pinned beta.2 interpretability map: https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/265c49d3a9d6a991a78b219fe482b0b4c0448e29/contracts/share2-interpretability-map-1.0.0.json
- Commit-pinned beta.2 evidence schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/265c49d3a9d6a991a78b219fe482b0b4c0448e29/contracts/share-score-evidence-1.0.0.json
- Versioned beta.2 pledge schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.6.0/schema/pledge-v2.0.0-beta.2.json
- Versioned beta.2 policy contract: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.6.0/contracts/rich-reharvest-policies-2.0.0.json
- Versioned pledge schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.5.0/schema/pledge-v2.0.0-beta.1.json
- Versioned rich fixture schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.5.0/schema/rich-reharvest-mapping-fixture-v1.json
- Frozen rubric contract: https://github.com/ConductScience-Foundation/share-pledges/blob/v0.3.0/contracts/share-rubric-2.0.0-beta.1.json
- Historical OpenAIRE receipt: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.4.0/receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json
- ShareScore archive: https://sharescore.org
- ConductScience: https://conductscience.com
- ConductScience Open Research: https://conductscience.org
- ConductScience Foundation: https://conductsciencefoundation.org
- Principal Author (Shuhan He): https://github.com/ShuhanCS

---

## License & Citation

The software is licensed under the [MIT License](LICENSE). Pledge files are public domain (CC0). See [CITATION.cff](CITATION.cff) for citation metadata.
