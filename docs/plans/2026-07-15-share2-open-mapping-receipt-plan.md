# OpenAIRE open-mapping receipt plan

Date: 2026-07-15
Plan version: 1.0.0
Registry base: 0.3.0
Target registry version: 0.4.0

## Outcome

Publish an auditable OpenAIRE adapter `1.1.0` receipt for the conservative
open-mapping correction observed in ShareScore score release `0.1.0`. The
receipt must account for exactly `740,112` formal-license aliases and the
`embargo` access alias, which together make exactly `740,997` currently
not-evaluable records evaluable.

This release does not change SHARE `2.0.0-beta.1`, the OpenAIRE supported
signal set (`A1`-`A4`), its 16-point ceiling, or repository attestation state.

## Scope

1. Add a machine-readable receipt containing exact normalized source strings,
   canonical states, observed counts, and the immutable production-audit IDs.
2. Exclude rights statements that require a governance decision, the explicit
   In Copyright value, and the unreviewed long tail from approved aliases.
3. Advance only OpenAIRE's adapter and affected rule identities to `1.1.0`/v2;
   preserve every signal support status and ceiling.
4. Validate receipt totals, allowlist/exclusion disjointness, mapping digests,
   and the unchanged rubric semantics with dependency-free tests.
5. Bump the pledge registry from `0.3.0` to `0.4.0` because this adds a new
   public, machine-readable provenance artifact.

## Release boundary

- Do not mutate or re-tag `v0.3.0`.
- Do not include Public Domain Mark, copyright, all-rights-reserved, or In
  Copyright strings in the approved alias set.
- Do not infer evidence from missing fields.
- Do not tag or deploy from this branch; the release coordinator will merge,
  pin, and tag the registry together with the matching implementation.

## Verification

- `python -m unittest discover -s tests -v`
- JSON parse and exact total reconciliation
- Git diff review confirming only OpenAIRE adapter execution identity changed
