# Changelog

All notable registry changes are documented here. Registry versions use
[Semantic Versioning](https://semver.org/).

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
