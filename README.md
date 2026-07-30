# SHARE Pledge Registry

Version `0.7.0` adds a pre-production ConductScience Data candidate pledge while
preserving the SHARE `2.0.0-beta.2` production pledges and score release `0.4.0`
from registry `0.6.0`. Candidate evidence is deliberately separate from the
frozen production universe: it does not establish support, award points, or
create a score release.

> **Release boundary:** These files are community assessments of the executable
> ShareScore adapter, not repository attestations. A repository capability says
> that its native harvest exposes enough evidence to evaluate a signal. The
> corresponding record still earns points only when its own evidence passes the
> commit-pinned scorer and emits the required beta.2 evidence sidecar receipt.

## Versioned artifacts

| Artifact | Version | Purpose |
|---|---:|---|
| Registry | `0.7.0` | Adds the ConductScience Data pre-production candidate registry |
| Production pledge set | `0.6.0` | Beta.2 compatibility mappings for score release `0.4.0` |
| SHARE rubric | `2.0.0-beta.2` | Medium-broad 25-signal semantic contract |
| Interpretability map | `1.0.0` | Approved evidence forms for beta.2 anyOf equivalence |
| Rich policy contract | `2.0.0` | Repository field/form policy and terminal partitions |
| Production adapter | `0.6.0` | Compatibility scorer implementation version |
| Rich fixture schema | `1.0.0` | Repository capability projection format |
| Historical pledge schema | `v1` | Preserved SHARE 1.x format |
| Candidate pledge schema | `1.0.0` | Strict pre-production identity, evidence, disclosure, and admission gate |

- Beta.2 rubric contract: [`contracts/share-rubric-2.0.0-beta.2.json`](contracts/share-rubric-2.0.0-beta.2.json)
- Beta.2 interpretability map: [`contracts/share2-interpretability-map-1.0.0.json`](contracts/share2-interpretability-map-1.0.0.json)
- Beta.2 policy contract: [`contracts/rich-reharvest-policies-2.0.0.json`](contracts/rich-reharvest-policies-2.0.0.json)
- Beta.2 pledge schema: [`schema/pledge-v2.0.0-beta.2.json`](schema/pledge-v2.0.0-beta.2.json)
- Beta.2 pledges: [`pledges/v2.0.0-beta.2/`](pledges/v2.0.0-beta.2/)
- Beta.2 capability projections: [`fixtures/v2.0.0-beta.2/`](fixtures/v2.0.0-beta.2/)
- Beta.2 migration inventory: [`migration/share-2.0.0-beta.2-status.json`](migration/share-2.0.0-beta.2-status.json)
- Beta.2 deterministic builder: [`scripts/build_beta2_compatibility_pledges.py`](scripts/build_beta2_compatibility_pledges.py)
- ConductScience Data candidate pledge: [`candidates/conductscience-data/pledge.json`](candidates/conductscience-data/pledge.json)
- ConductScience Data candidate fixture: [`candidates/conductscience-data/fixture.json`](candidates/conductscience-data/fixture.json)
- Candidate pledge schema: [`schema/candidate-pledge-1.0.0.json`](schema/candidate-pledge-1.0.0.json)
- Candidate fixture schema: [`schema/candidate-evidence-fixture-1.0.0.json`](schema/candidate-evidence-fixture-1.0.0.json)
- Candidate deterministic builder: [`scripts/build_conductscience_data_candidate.py`](scripts/build_conductscience_data_candidate.py)
- Rubric contract: [`contracts/share-rubric-2.0.0-beta.1.json`](contracts/share-rubric-2.0.0-beta.1.json)
- Pledge schema: [`schema/pledge-v2.0.0-beta.1.json`](schema/pledge-v2.0.0-beta.1.json)
- Rich capability schema: [`schema/rich-reharvest-mapping-fixture-v1.json`](schema/rich-reharvest-mapping-fixture-v1.json)
- Adapter contract: [`docs/adapter-contract-2.0.0-beta.1.md`](docs/adapter-contract-2.0.0-beta.1.md)
- Native pledges: [`pledges/v2.0.0-beta.1/`](pledges/v2.0.0-beta.1/)
- Capability projections: [`fixtures/v2.0.0-beta.1/`](fixtures/v2.0.0-beta.1/)
- Migration inventory: [`migration/share-2.0.0-beta.1-status.json`](migration/share-2.0.0-beta.1-status.json)
- Beta.1 deterministic builder: [`scripts/build_native_pledges.py`](scripts/build_native_pledges.py)

The beta.2 semantic contract SHA-256 is
`18a7ad85ce8e31cee4d5a9d1b8149bb3a41eea6c82e60eb3cf9cc5a0cd156779`.
The beta.2 semantic policy SHA-256 is
`d561b7e0eaa1f31d1ea624334731f6dedb16b5bd0a0a6cb75d2d32388079824f`.

## ConductScience Data candidate boundary

The ConductScience Data pledge is a draft, operator-authored candidate. It
binds the public ShareScore adapter mapping and expected fixture to immutable
commit and SHA-256 identities, and it partitions all 25 signal families into
candidate-evidence and missing-evidence surfaces. These labels describe adapter
inputs only; the adapter does not calculate a score.

The candidate remains outside comparisons and production score releases until
the repository's public API, landing page, file download, dataset DOI,
preservation evidence, independent harvest, and immutable ShareScore receipt
are reproducible. Registry `0.6.0`'s eleven production labels and
`76,402,788`-record universe remain unchanged.

The ShareScore and pledge-registry GitHub repositories are currently private.
Commit-pinned GitHub URLs in the pledge are therefore maintainer provenance,
not public evidence. The contract marks them `private` and separately records a
pending unauthenticated mirror under
`https://sharescore.org/contracts/conductscience-data/`. Public inspectability
is not satisfied until those mirror URLs resolve and their bytes match the
recorded SHA-256 values. Candidate `$schema` links and the rubric manifest also
target the planned ShareScore contract host so public validation will not
depend on private GitHub access.

ConductScience operates both the candidate repository and ShareScore. The
pledge therefore identifies itself as operator-authored rather than an
independent rating, and states that ShareScore evaluates sharing quality and
reuse-readiness rather than scientific correctness. The registry publisher is
recorded separately as ConductScience Foundation to preserve current repository
provenance while organizational-transition work remains outside this release.

## Beta.2 Compatibility Matrix

All eleven repository labels in the frozen `76,402,788`-record production
universe have an explicit terminal mapping for each of the 25 signals.
Unsupported and not-evaluable signals score zero; the denominator remains 25.

| Repository | Supported signal count | Ceiling | Not evaluable |
|---|---:|---:|---|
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

The beta.2 registry contains 141 supported signal instances, 8 not-evaluable
instances, and 126 unsupported instances. R signals are supported only where the
policy has a source-backed file, archive-member, wiki, or linked-code surface.
Figshare remains zero-ceiling unsupported until an approved rich policy is
available.

## Evidence and execution

The beta.2 capability matrix is a direct projection of the rich policy contract
at share-implementation commit
`265c49d3a9d6a991a78b219fe482b0b4c0448e29`. The builder stores only stable,
commit-pinned or release-tagged HTTPS evidence. It does not read local harvest
databases or machine-specific paths.

The fixture JSON files are repository capability projections, not synthetic
records and not positive attestations. Each fixture records the production
record count, captured signal IDs, exact terminal sets, field evaluation
semantics, and native-membership miss count.

`supported` means the native mapping can evaluate the signal through one or more
approved beta.2 evidence forms. An observed absence is a valid negative result
when the scorer completely inspected the source. A null or unavailable source
field remains source-missing where the policy defines that boundary.
`not_evaluable` is reserved for a captured surface whose provenance or meaning
cannot establish the SHARE signal.

The historical OpenAIRE adapter `1.1.0` normalized-snapshot receipt remains at
[`receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json`](receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json).
It is retained for audit history and is not an executable dependency of the
native `2.0.0` adapter.

## Updating a beta.2 pledge

1. Update the vendored beta.2 contracts from a commit-pinned
   share-implementation release.
2. Keep the rubric version and semantic hashes unchanged unless a separate
   rubric release is approved.
3. Run `python scripts/build_beta2_compatibility_pledges.py` to regenerate
   fixtures, mappings, canonical digests, ceilings, schema, and migration notes.
4. Confirm every URL is immutable or official, every mapping has a terminal
   state, every supported mapping declares approved form IDs, and no local path
   or mutable branch reference was introduced.
5. Run the full dependency-free test suite.

```powershell
python -m unittest discover -s tests -v
```

## Full URLs

- SHARE implementation beta.2 source: https://github.com/ConductScience-Foundation/share-implementation/tree/265c49d3a9d6a991a78b219fe482b0b4c0448e29
- Commit-pinned beta.2 policy: https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/265c49d3a9d6a991a78b219fe482b0b4c0448e29/contracts/rich-reharvest-policies-2.0.0.json
- Commit-pinned beta.2 interpretability map: https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/265c49d3a9d6a991a78b219fe482b0b4c0448e29/contracts/share2-interpretability-map-1.0.0.json
- Commit-pinned beta.2 evidence schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-implementation/265c49d3a9d6a991a78b219fe482b0b4c0448e29/contracts/share-score-evidence-1.0.0.json
- Registry repository: https://github.com/ConductScience-Foundation/share-pledges
- Authenticated candidate pledge source: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.7.0/candidates/conductscience-data/pledge.json
- Authenticated candidate fixture source: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.7.0/candidates/conductscience-data/fixture.json
- Authenticated adapter mapping source: https://raw.githubusercontent.com/ShuhanCS/sharescore/4d207d5afdcabc46c71c4e338573727c0032bbc6/integrations/conductscience-data/mappings/conductscience-data-public-record-1.0.0.json
- Planned public contract mirror: https://sharescore.org/contracts/conductscience-data/
- Versioned beta.2 pledge schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.6.0/schema/pledge-v2.0.0-beta.2.json
- Versioned beta.2 policy contract: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.6.0/contracts/rich-reharvest-policies-2.0.0.json
- Versioned pledge schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.5.0/schema/pledge-v2.0.0-beta.1.json
- Versioned rich fixture schema: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.5.0/schema/rich-reharvest-mapping-fixture-v1.json
- Frozen rubric contract: https://github.com/ConductScience-Foundation/share-pledges/blob/v0.3.0/contracts/share-rubric-2.0.0-beta.1.json
- Historical OpenAIRE receipt: https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v0.4.0/receipts/v2.0.0-beta.1/openaire-adapter-1.1.0.json
- Live ShareScore platform: https://sharescore.org/

## License

The software is licensed under the [MIT License](LICENSE). Pledge files are
public domain (CC0).
