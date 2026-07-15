# Frozen-Record Adapter Contract for SHARE 2.0.0-beta.1

This document defines the production profile used by the version-bound pledge
files under `pledges/v2.0.0-beta.1/`. It is for scoring-engine implementers and
registry reviewers. The profile covers the exact `76,402,788`-record frozen
baseline across eleven repository labels. It does not claim repository
attestation, rubric adoption, or live deployment.

## Production profile

The beta JSON Schema remains backward-compatible with the earlier synthetic
example. Every production-profile pledge additionally includes:

- `adapter.id`: the stable executable dispatch identity;
- `adapter.version`: the adapter contract version;
- `adapter.snapshot_scope`: always `frozen-normalized-records` for this release;
- `adapter.source_schema`: the normalized evidence projection and its digest;
- `adapter.fixture`: one audited record projection and its digest;
- `adapter.mapping_digest`: a digest over the executable signal mapping;
- `signals.<ID>.support_status`: one of `supported`, `unsupported`, or
  `not_evaluable` for every one of the 25 signals.

The shared normalized schema is
https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.3.0/schema/normalized-record-v1.json.
An absent fixture property makes no positive or negative record-level claim;
fixtures are compact, audited projections rather than invented complete rows.

## Support states

- `supported`: the frozen schema retains enough depositor or isolatable mixed
  evidence to execute the named rule. A record can still fail the rule or be
  non-evaluable when its value is missing.
- `unsupported`: the repository transform retains no field capable of deciding
  the exact signal. Every record receives a terminal zero-point unsupported
  result for that signal.
- `not_evaluable`: a related field is present, but its meaning, granularity, or
  provenance cannot decide the exact signal. Every record receives a terminal
  zero-point not-evaluable result until the adapter is enriched.

The compatibility boolean must agree: `supported` is `true` only when
`support_status` is `supported`.

## Canonical hashes

`source_schema.sha256` and `fixture.sha256` use `json-sort-keys-v1`: parse the
JSON, serialize UTF-8 with object keys sorted, no insignificant whitespace,
commas as `,`, colons as `:`, and Unicode characters unescaped, then compute
SHA-256.

`mapping_digest.value` uses the same canonicalization over exactly this object:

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

This digest changes whenever executable support, provenance, field selection,
or rule identity changes. Prose and evidence URLs do not change execution and
are deliberately outside the digest.

## Exact adapter receipts

An adapter can publish a tag-pinned receipt when production evidence justifies
an exact vocabulary correction without changing rubric semantics or repository
capability. A receipt records the complete normalized source strings, canonical
states, observed counts, exclusions, and score-run provenance. It is executable
input, not a repository attestation or a license-policy inference.

OpenAIRE adapter `1.1.0` is bound to:

https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.4.0/receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json

Its approved set contains 34 formal-license strings observed across `740,112`
rows and the exact access alias `embargo -> embargoed`. The legacy parser
already recognizes one 57-row Creative Commons fixture, so the projected net
license delta is `740,055`. Adding the access alias's 885-row net delta produces
a projected `740,940` newly evaluable records and `59,305,020` remaining
not-evaluable records. The published production run is the final authority for
release counts. Public Domain Mark, copyright, all-rights-reserved, In
Copyright, and the unreviewed long tail remain outside the approved mapping.

## Rule identities

| Rule | Positive decision |
|---|---|
| `access.declared.v1` | Case-fold and normalize whitespace. Accept `open`, `public`, `embargoed`, `restricted`, `closed`, and `controlled`; normalize `open access`/`open_access` to `open` and `public access`/`publicly available` to `public`. |
| `description.substantive.v1` | Strip HTML and normalize whitespace; reject text consisting only of one or more `n/a`, `na`, `none`, `unknown`, or `no description` placeholder tokens; otherwise require at least 100 Unicode characters. |
| `embargo.inactive.v1` | Access must normalize to `open` or `public`, and `embargo_date` must be explicitly null or blank. `embargoed`, `restricted`, `closed`, and `controlled` fail. A non-empty embargo date is not evaluable because this snapshot-bound adapter has no evaluation date in its identity. |
| `funding.present.v1` | `funder_id` is exactly `true`. The historical field name denotes normalized funding presence, not necessarily a persistent identifier. |
| `geo.overall-design.v1` | HTML-stripped, whitespace-normalized text following the stable `Overall Design:` marker contains at least 20 characters. |
| `geo.subject-type.v1` | Only index 1 of the ordered keyword projection is the GEO source-Type slot. It must case-insensitively start with one of the frozen profiling families; identical text in any other keyword never qualifies. A missing slot is not evaluable. |
| `license.recognized.v1` | The normalized value resolves exactly to the frozen SPDX, Creative Commons, Open Data Commons, or public-domain vocabulary; generic text and access sentinels fail. `us-pd` is the NASA public-domain identifier. |
| `license.open-data.v1` | The resolved license is in the adapter version's open-data/public-domain allowlist; unknown, custom, and noncommercial-only terms fail. |
| `openneuro.version-doi.v1` | Case-insensitive DOI matches `10.18112/openneuro.ds<digits>.v<major>.<minor>.<patch>`, optionally followed by a query or fragment. A version-looking identifier outside that OpenNeuro pattern fails. |
| `readme.present.v1` | `has_readme` is exactly `true` and the repository transform is documented as a depositor-visible native file-tree detector. |

OpenAIRE adapter `1.1.0` advances only the affected rule identities. All other
repositories remain on their v1 rules until their own adapter evidence changes.

| Rule | Decision relative to v1 |
|---|---|
| `access.declared.v2` | Apply `access.declared.v1`, plus the receipt's exact `embargo -> embargoed` alias. |
| `license.recognized.v2` | Apply `license.recognized.v1`, plus exact source-string-to-canonical-ID entries from the approved receipt. No unlisted URL or rights string is inferred. |
| `license.open-data.v2` | Resolve through `license.recognized.v2`, then return the exact A3 state recorded for the approved alias. Unknown and excluded values remain not evaluable. |
| `embargo.inactive.v2` | Apply `embargo.inactive.v1`, with exact `embargo` normalized to `embargoed`; the resulting A4 state is absent. |

All comparisons are case-insensitive only where the rule explicitly normalizes
a controlled token. A missing field never silently becomes a negative claim.

## Evidence boundary and later enrichment

Repository documentation establishes the meaning of native source fields. The
committed fixture and adapter audit establish what the frozen ShareScore record
actually retained. Both are required for a supported mapping.

Views, downloads, citations, derivatives, and mentions are outcomes and never
become scoring evidence. Legacy `version_ledger` and `versioning_available`
booleans do not prove E4 unless a retained source-native version identifier or
history relationship independently establishes the decision. Raw API or file
enrichment can raise a later adapter's ceiling without changing the frozen
`2.0.0-beta.1` rubric meaning.
