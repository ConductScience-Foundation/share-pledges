# Contributing a SHARE 2.0 Beta Pledge

This registry accepts reviewable, snapshot-bound adapter work for SHARE
`2.0.0-beta.1`. The rubric is a validated candidate, not adopted or live, so a
merged pledge is not a claim that scoring has been executed or deployed.

## Do not edit v1 in place

Files under `pledges/`, `schema/pledge-v1.json`, and `examples/template.json`
are preserved SHARE 1.x history. Their short identifiers cannot be renamed into
the v2 vocabulary because some meanings changed. Start a separate versioned
beta pledge from [`examples/pledge-v2.0.0-beta.1.json`](examples/pledge-v2.0.0-beta.1.json).

## Before mapping

Read:

1. [`contracts/share-rubric-2.0.0-beta.1.json`](contracts/share-rubric-2.0.0-beta.1.json)
2. [`docs/signals-2.0.0-beta.1.md`](docs/signals-2.0.0-beta.1.md)
3. [`docs/migrations/share-2.0.0-beta.1.md`](docs/migrations/share-2.0.0-beta.1.md)
4. [`schema/pledge-v2.0.0-beta.1.json`](schema/pledge-v2.0.0-beta.1.json)
5. [`docs/adapter-contract-2.0.0-beta.1.md`](docs/adapter-contract-2.0.0-beta.1.md)

The JSON contract is authoritative if prose and code ever disagree.

## Mapping requirements

For each of the 25 signal IDs:

- `supported` states whether this repository exposes enough public evidence to
  make the exact contract decision.
- `support_status` is explicitly `supported`, `unsupported`, or
  `not_evaluable` in every production-profile pledge.
- `provenance` is `depositor`, `system`, `mixed`, or `unverified`.
- `field` and `rule` identify how a supported decision is measured.
- `evidence` contains at least one full HTTPS URL and a concise explanation.
- `notes` records limitations, applicability, or the depositor/system boundary.

A supported signal must have a non-empty field and rule and must use depositor
or isolatable mixed provenance. System-generated values do not earn points. If
mixed provenance cannot be separated into a depositor-controlled stratum, mark
the signal unsupported.

Production-profile pledges also bind a stable adapter identity to the immutable
source schema and audited fixture at
https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.3.0/schema/normalized-record-v1.json.
Recompute the canonical resource and mapping digests whenever executable input
or mapping fields change.

## Ceiling requirements

The score denominator is fixed at 25. Unsupported and non-evaluable signals
score zero. A repository's beta ceiling is:

`supported_signal_count * 4`

The `supported_signal_ids`, count, and score must agree with the mapping objects.
Keep `verified` false until the ceiling has been independently checked.

## Status and attestation

Use the least-advanced state that the evidence supports:

- `draft`
- `community_assessed`
- `repository_attested`
- `verified`
- `deprecated`

Repository attestation is separate from community mapping. Do not set an
attestation timestamp, method, or evidence URL until that action occurred.

## Pull request contents

Submit together:

1. the new versioned beta pledge;
2. its entry update in
   `migration/share-2.0.0-beta.1-status.json`;
3. tests or fixtures needed to verify repository-specific measurement rules;
4. a short note describing evidence reviewed and unresolved limitations.

Do not claim repository attestation, executed full-corpus scoring,
cross-repository predictive validation, adoption, or live deployment unless
separate authoritative evidence establishes it.

## Validate locally

```powershell
python -m unittest discover -s tests -v
```

The validation suite uses only Python's standard library. A pull request is not
ready while JSON, schema, semantic identity, provenance, ceiling, or migration
inventory checks fail.

Questions can be filed at:
https://github.com/ConductScience-Foundation/share-pledges/issues
