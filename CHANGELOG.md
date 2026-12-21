# Changelog

All notable registry changes are documented here. Registry versions use
[Semantic Versioning](https://semver.org/).

## [0.8.0] - 2026-12-21

### Added

- Added a strict, operator-authored ConductScience Data (`https://conductscience.org/data`,
  DataCite prefix `10.55157/csd.*`) candidate pledge and evidence fixture projection
  pinned to ShareScore adapter commit `4d207d5afdcabc46c71c4e338573727c0032bbc6`.
- Added candidate pledge and fixture JSON Schemas plus an offline, atomic,
  deterministic builder (`scripts/build_conductscience_data_candidate.py`) and
  verification suite (`tests/test_conductscience_data_candidate.py`).
- Added machine-readable conflict-of-interest, common-operation, metric-scope,
  and registry-publisher disclosures alongside pointers to live 6-layer
  metascoring and SHARE 2.0 (`CS-STD-002`) evaluation on
  `https://conductscience.org/metrics`.
- Added explicit private-source and pending-public-mirror states so immutable
  maintainer provenance cannot be mistaken for unauthenticated public access.

### Preserved

- The candidate is not admitted to the frozen 11-repository global baseline and
  assigns no terminal signal points inside the candidate manifest.
- Registry `0.6.0` production pledges (`11` repository labels, `76,402,788`
  records) and registry `0.7.0` (`pledges/collections/ccdi-data-catalog.json`,
  `450` records) remain unchanged.
- All historical pledge, fixture, rubric, policy, migration, and score-release
  artifacts remain byte-for-byte unchanged.

## [0.7.0] - 2026-08-30

### Added

- Added a community-assessed pledge for the complete 450-record CCDI Data
  Catalog public metadata collection.
- Bound five SHARE `2.0.0-beta.2` signals and a 20-point ceiling to the exact
  `share-implementation` adapter commit and profile digest.
- Added a focused partition and identity test for all 25 terminal signals.

### Boundary

- The pledge does not treat a dbGaP accession or repository URL as proof of
  access, consent, data-use, license, or file evidence.
- The pledge does not change the existing 11-repository global release.

## [0.6.0] - 2026-07-17

### Added

- Added SHARE `2.0.0-beta.2` medium-broad compatibility pledges for all eleven
  production repository labels.
- Vendored the beta.2 rubric, `share2-interpretability-map` `1.0.0`, and rich
  re-harvest policy contract `2.0.0` from share-implementation commit
  `265c49d3a9d6a991a78b219fe482b0b4c0448e29`.
- Added a strict beta.2 pledge schema requiring supported signals to declare
  approved evidence form IDs and field/form bindings.
- Added generated beta.2 fixtures and a migration inventory summarizing 141
  supported signal instances, 8 not-evaluable instances, and 126 unsupported
  instances.

### Changed

- Advanced the registry to the score-release `0.4.0` compatibility policy while
  preserving the fixed 25-signal denominator and 4-point signal value.
- Broadened repository mappings through approved beta.2 form equivalence, closer
  to SHARE 1.0 pledge behavior, while requiring positive evidence sidecar
  receipts for record-level scoring.
- Reintroduced file-evidence support where the beta.2 policy has a source-backed
  file surface, including Zenodo R1-R5 and OSF's concept-evidence pledge.

### Preserved

- All registry `0.5.0` / SHARE `2.0.0-beta.1` artifacts remain unchanged.
- Outcome fields such as views, downloads, citations, derivatives, and mentions
  remain unscored.
- Figshare remains explicit zero-ceiling unsupported until an approved rich
  policy is available.

## [0.5.0] - 2026-07-16

### Added

- Added a strict rich re-harvest capability schema and deterministic builder
  for all eleven production repository labels.
- Recorded the exact `76,402,788` production-record universe, all native field
  bindings, per-field evaluation semantics, and the `1,378` frozen IDs without
  native membership.
- Added commit-pinned scorer and supported-set provenance from
  share-implementation commit
  `6d34d989ea34904ee23c2c244342f2350e6e5d69`.

### Changed

- Replaced registry `0.4.0`'s normalized-snapshot production mappings with
  native rich re-harvest mappings for score release `0.3.0`.
- Advanced every production adapter to `2.0.0`, changed the snapshot scope to
  `rich-reharvest-2026-07-15`, recomputed all fixture and mapping digests, and
  reconciled ceilings to the production scorer.
- Reduced repository-level `not_evaluable` mappings to OpenAIRE S1, S3, and E4;
  all other non-supported signals are explicit `unsupported` mappings.
- Kept exact membership misses as record-level all-zero unsupported tombstones
  without changing repository capability ceilings.

### Preserved

- SHARE rubric `2.0.0-beta.1`, its semantic hashes, every historical SHARE 1.x
  artifact, and the OpenAIRE adapter `1.1.0` historical receipt are unchanged.
- R1-R5 remain unsupported pending the separately versioned `0.4.0`
  file-evidence score release.

## [0.4.0] - 2026-07-15

### Added

- Added a machine-readable OpenAIRE adapter `1.1.0` receipt with 34 exact
  formal-license alias strings across 740,112 observed rows, one exact access
  alias, production score-run provenance, A2/A3 decisions, and full
  reconciliation. One 57-row fixture was already recognized by adapter
  `1.0.0`, so the projected net-new license delta is 740,055 and the combined
  projected net delta is 740,940.
- Added explicit exclusions for 61,105 governance-decision rights strings,
  32,873 In Copyright values, and the 704-record unreviewed long tail.

### Changed

- Advanced the OpenAIRE adapter to `1.1.0` and the affected A1-A4 rule
  identities to v2 without changing pledge/rubric version `2.0.0-beta.1`,
  supported signals, or its 16-point ceiling.
- Documented exact adapter receipts and their evidence boundary.

### Preserved

- SHARE `2.0.0-beta.1`, all other adapter versions and mappings, the frozen
  source schema, and the immutable registry `v0.3.0` artifacts are unchanged.
- Missing, unlisted, and governance-decision values remain not evaluable.

## [0.3.0] - 2026-07-14

### Added

- Added snapshot-bound SHARE `2.0.0-beta.1` pledges and audited fixture
  projections for all eleven repository labels in the exact `76,402,788`-record
  baseline, including conservative zero-ceiling mappings for Figshare and OSF.
- Added a normalized evidence schema, stable executable adapter identities,
  canonical resource and mapping digests, and documented rule identities.
- Added explicit `supported`, `unsupported`, and `not_evaluable` mapping states
  while retaining the compatibility `supported` boolean.
- Froze standalone expected mapping digests, executable rule IDs, and all 45
  pledge-level `not_evaluable` decisions; verified all eleven support ceilings
  against the matching implementation policy.
- Added the full MIT License text.

### Changed

- Reconciled the migration inventory to eleven version-bound beta pledges and
  computed fixed-denominator ceilings from the supported mappings.
- Expanded validation to check every production-profile pledge, all 25 terminal
  states, evidence URLs, canonical digests, fixture schemas, ceiling arithmetic,
  corpus-label coverage, and continued v1 immutability.
- Kept outcome counts, hardcoded defaults, and provenance-ambiguous legacy
  booleans outside SHARE 2 scoring.
- Reconciled executable semantics for access vocabulary, placeholder
  descriptions, embargo state, GEO source-Type slots, NASA public-domain
  licensing, and versioned OpenNeuro DOIs.

### Preserved

- All historical v1 pledges, `schema/pledge-v1.json`, and
  `examples/template.json` remain byte-for-byte unchanged.
- SHARE `2.0.0-beta.1` remains a validated candidate; this registry release
  does not claim repository attestation, adoption, live scoring, or deployment.

## [0.2.0] - 2026-07-13

### Added

- Vendored the exact SHARE `2.0.0-beta.1` semantic contract with its validation
  and source receipts.
- Added a strict beta pledge schema requiring explicit rubric identity, status,
  semantic hashes, all 25 mappings, provenance evidence, and ceiling data.
- Added a synthetic beta pledge example and an honest migration-status inventory.
- Added dependency-free validation tests for schema structure, contract identity,
  ceiling arithmetic, and legacy artifact hashes.

### Changed

- Documented SHARE 2.0 as a validated candidate that is neither adopted nor live.
- Marked the existing v1 registry as historical and structurally unreconciled
  instead of presenting its counts as current SHARE 2.0 coverage.

### Preserved

- All files in `pledges/`, `schema/pledge-v1.json`, and
  `examples/template.json` are unchanged. No v1 identifier is silently assigned
  a SHARE 2.0 meaning.
