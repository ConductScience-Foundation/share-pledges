# SHARE 2.0 Beta.2 Compatibility Pledges Plan

## Goal

Publish registry `0.6.0` artifacts for SHARE `2.0.0-beta.2` that expose the
medium-broad, SHARE 1.0-like compatibility mapping for each production
repository label.

## Scope

- Preserve all `2.0.0-beta.1` / registry `0.5.0` files as historical artifacts.
- Vendor the beta.2 rubric and rich re-harvest policy contract from
  share-implementation commit
  `265c49d3a9d6a991a78b219fe482b0b4c0448e29`.
- Generate parallel beta.2 pledge and fixture directories:
  - `pledges/v2.0.0-beta.2/`
  - `fixtures/v2.0.0-beta.2/`
  - `migration/share-2.0.0-beta.2-status.json`
- Add a strict beta.2 pledge schema that requires approved evidence form IDs for
  every supported signal.

## Mapping Policy

The registry should broaden supported evidence forms, not the score math.
The denominator remains 25 and each present signal remains 4 points. A
repository may support a signal through any approved form in the beta.2
interpretability map, but a positive record-level score still requires an
evidence sidecar receipt with the matched `form_id`, source locator, observation
time, and mapping version.

Unsupported and not-evaluable states stay explicit. Outcome fields such as
views, downloads, citations, derivatives, and mentions remain unscored.

## Verification

- Validate beta.1 tests still pass after the registry version bump.
- Validate all beta.2 pledges are generated from the vendored policy contract.
- Validate every beta.2 supported signal has at least one approved form ID from
  `share2-interpretability-map-1.0.0.json`.
- Validate ceilings equal `supported_signal_count * 4`.
- Validate no beta.2 supported mapping uses outcome metrics.
