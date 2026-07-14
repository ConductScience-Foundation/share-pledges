# Changelog

All notable registry changes are documented here. Registry versions use
[Semantic Versioning](https://semver.org/).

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
