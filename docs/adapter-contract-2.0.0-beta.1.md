# Native Rich Re-harvest Adapter Contract for SHARE 2.0.0-beta.1

This document defines registry `0.5.0`'s production profile for the eleven
version-bound pledges under `pledges/v2.0.0-beta.1/`. It covers the frozen
`76,402,788` production `records.id` universe scored by the native rich
re-harvest in score release `0.3.0`. It does not claim repository attestation
or change the frozen SHARE `2.0.0-beta.1` rubric.

## Production identity

Every production pledge binds these executable resources:

- `adapter.id`: stable repository dispatch identity;
- `adapter.version`: `2.0.0`, reflecting the normalized-to-native input
  boundary change;
- `adapter.snapshot_scope`: `rich-reharvest-2026-07-15`;
- `adapter.source_schema`: the versioned rich capability schema and canonical
  digest;
- `adapter.fixture`: the repository capability projection and canonical digest;
- `adapter.mapping_digest`: the canonical executable signal mapping;
- `signals.<ID>.support_status`: `supported`, `unsupported`, or
  `not_evaluable` for each of the 25 signals.

The capability schema is
https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.5.0/schema/rich-reharvest-mapping-fixture-v1.json.

The executable source is pinned to share-implementation commit
`6d34d989ea34904ee23c2c244342f2350e6e5d69`:

- https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/6d34d989ea34904ee23c2c244342f2350e6e5d69/scoring/tier1_score.py
- https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/6d34d989ea34904ee23c2c244342f2350e6e5d69/docs/plans/tier1/tier1-pledge-supported-sets.json
- https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/6d34d989ea34904ee23c2c244342f2350e6e5d69/docs/plans/tier1/agent-3-missing-repos.md
- https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/6d34d989ea34904ee23c2c244342f2350e6e5d69/docs/plans/tier1/agent-4-partial-repos.md

## Capability versus record state

The registry separates repository capability from record-level evidence:

- `supported`: the native source can evaluate the signal with the named
  commit-pinned rule. A particular record may still produce present, absent,
  or source-missing according to that rule.
- `unsupported`: the audited native source cannot evaluate the signal. The
  terminal score contribution is zero.
- `not_evaluable`: a related source field exists, but provenance or semantics
  prevent it from deciding the exact SHARE signal. The terminal score
  contribution is zero.

OpenAIRE S1, S3, and E4 are the only repository-level `not_evaluable`
mappings. The corresponding importer-derived fields cannot establish native
geographic coverage, contributor-role evidence, or version identity.

The compatibility `supported` boolean is true only when `support_status` is
`supported`.

## Native membership boundary

The exact frozen universe has `1,378` IDs without a native membership match:

| Repository | Missing IDs |
|---|---:|
| ClinicalTrials.gov | 8 |
| Dryad | 60 |
| GEO | 43 |
| NASA | 186 |
| OpenNeuro | 299 |
| SRA | 782 |

Each unmatched record receives an all-zero record-level `unsupported` result.
This is a membership tombstone, not evidence that the repository lacks the
capabilities listed in its pledge. It never fabricates positive, negative, or
not-evaluable signal evidence and does not lower a repository ceiling.

Figshare and OSF have no native snapshot in score release `0.3.0`; their
repository capability sets and ceilings are explicitly zero.

## Field evaluation semantics

The fixtures declare the scorer boundary for every captured field:

- `canonical-present-or-source-missing`: the scorer's `_present` predicate
  classifies nonempty or true native evidence as present; null, false, empty
  collections, and empty/sentinel text are source-missing.
- `observed-presence-or-absence`: an explicit observed boolean or collection
  state establishes presence or absence.
- `audited-binary-presence-or-absence`: EDI's audited signal flag establishes
  the binary decision.
- `provenance-rejected-not-evaluable`: the field exists, but cannot establish
  the signal because its provenance or meaning is invalid for that purpose.

OpenAIRE S4 and H5 use observed presence-or-absence. Its A1, A2, A3, and A5
use the canonical present/source-missing predicate. Zenodo uses observed
presence-or-absence for its audited native fields. EDI uses audited binary
flags.

R1-R5 are deliberately unsupported in score release `0.3.0`. They are reserved
for the separately versioned file-evidence score release `0.4.0`.

## Canonical hashes

`source_schema.sha256` and `fixture.sha256` use `json-sort-keys-v1`: parse JSON,
serialize UTF-8 with keys sorted, no insignificant whitespace, commas as `,`,
colons as `:`, and Unicode unescaped, then compute SHA-256.

`mapping_digest.value` uses the same canonicalization over exactly:

```json
{
  "adapter_id": "<adapter.id>",
  "adapter_version": "<adapter.version>",
  "repository_id": "<repository.id>",
  "signals": {
    "<signal-id>": {
      "field": "<field-or-null>",
      "provenance": "<provenance>",
      "rule": "<rule-or-null>",
      "support_status": "<support-status>"
    }
  }
}
```

This digest changes when executable support, provenance, field selection, or
rule identity changes. Evidence prose is deliberately outside the digest.

## Historical receipt boundary

The OpenAIRE adapter `1.1.0` receipt remains immutable at
https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.4.0/receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json.
It documents normalized-snapshot vocabulary work and is retained as historical
audit evidence. Native adapter `2.0.0` does not load it and does not inherit its
old A1-A4 capability set.

## Deterministic maintenance

Run `python scripts/build_native_pledges.py` after changing the reviewed
constants. The builder emits all eleven capability projections and pledges,
recomputes canonical hashes and ceilings, and updates the migration inventory.
It deliberately has no local-harvest or absolute-path input.
