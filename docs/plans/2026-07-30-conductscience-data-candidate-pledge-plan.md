# ConductScience Data Candidate Pledge Plan

- Date: 2026-07-30
- Repository: `share-pledges`
- Branch: `feat/conductscience-data-pledge`
- Audience: ShareScore, ConductScience Data, and pledge-registry maintainers
- Status: Implemented locally; awaiting PR review and public-mirror follow-on

## Outcome

Prepare a strict, versioned candidate pledge for ConductScience Data that binds
the public adapter artifacts created in the ShareScore repository while clearly
separating pilot evidence from production scoring. The candidate must be public
and reproducible, but it must not silently enter the frozen SHARE 2 production
universe or claim a score, DOI, public deployment, storage, or preservation
evidence that does not yet exist. Because both source repositories are private,
the release must also identify a pending unauthenticated public mirror rather
than treating raw GitHub URLs as public evidence.

## Design

- Release the additive candidate registry as `0.7.0`.
- Preserve the historical `0.6.0` beta.2 production matrix unchanged.
- Pin the ShareScore adapter mapping and deterministic fixture to immutable
  commit `4d207d5afdcabc46c71c4e338573727c0032bbc6`.
- Record both raw-artifact and canonical JSON SHA-256 values.
- List candidate versus missing evidence surfaces for all 25 SHARE signals;
  neither state awards points or establishes repository support.
- Mark the pledge `draft`, operator-authored, excluded from production, and
  without a score release.
- Mark GitHub source artifacts `private` and the ShareScore-hosted public mirror
  `pending_release` until unauthenticated digest verification passes.
- Make common ConductScience operation and the limits of ShareScore visible and
  machine-readable while distinguishing the current registry publisher.

## Deliverables

1. Strict candidate-pledge and candidate-fixture JSON Schemas.
2. A dependency-free deterministic builder.
3. Generated ConductScience Data candidate pledge and fixture.
4. Tests for hashes, exact signal partition, immutable URLs, disclosure,
   non-admission, and deterministic rebuilding.
5. Registry `0.7.0` changelog and README documentation.

## Verification

- `python scripts/build_conductscience_data_candidate.py --check`
- `python -m unittest discover -s tests -v`
- `python -m compileall -q scripts tests`
- `bandit` on the new Python files, when available.
- `detect-secrets` review of the task files.
- `git diff --check`

Completed on 2026-07-30:

- Candidate builder `--check` passed and an atomic rebuild produced identical
  pledge and fixture bytes.
- All 37 registry tests passed, including the historical beta.1/beta.2 suites.
- Both candidate artifacts validated against their strict public JSON Schemas.
- Python compilation and medium-or-higher Bandit checks passed.
- `detect-secrets` reported zero findings in the task files.
- Authenticated GitHub source reads reproduced both recorded raw and canonical
  SHA-256 values without persisting a credential.
- Repository visibility inspection confirmed that `sharescore` and
  `share-pledges` are private; the contract therefore records private source and
  a pending ShareScore-hosted public mirror.

## Semver decision

Originally prepared against `0.6.0` as `0.7.0` on 2026-07-30; after PR #2 (`ccdi-data-catalog` collection pledge) took `0.7.0` on 2026-08-30, rebased onto `master` and released as `0.8.0` on 2026-12-21 with ConductScience Data (`https://conductscience.org/data`, prefix `10.55157/csd.*`) conflict-of-interest disclosure and `https://conductscience.org/metrics` links. This is an additive minor release because it introduces a new candidate contract family while leaving every existing production pledge, collection pledge, score universe, schema, and historical receipt unchanged.

## Follow-on gates

- Merge the ShareScore adapter and candidate-pledge PRs.
- Publish/tag registry `0.7.0`, then bind its immutable pledge URL and digest in
  the ShareScore adapter package.
- Add the deployed ShareScore evaluator/harvest endpoint.
- Admit ConductScience Data to a production score release only after a public
  record, API, file download, and full evidence receipt are independently
  reproducible.
