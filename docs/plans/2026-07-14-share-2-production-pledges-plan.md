# SHARE 2 Snapshot-Bound Pledge Release Plan

**Date:** 2026-07-14  
**Registry release:** `0.3.0`  
**Rubric target:** `2.0.0-beta.1` (`validated_candidate`, not adopted, not live)

## Audience and outcome

This plan is for registry maintainers and scoring-engine implementers. It turns
the frozen ShareScore `records` snapshot into eleven executable, version-bound
repository mappings. Every retained record can reach a terminal signal result,
but a mapping is counted as supported only when the frozen normalized fields
retain enough depositor-controlled evidence to decide the exact SHARE 2 signal.

## Version decision

The registry moves from `0.2.0` to `0.3.0`. This is a minor pre-1.0 release
because it adds production-oriented snapshot mappings and an additive pledge
contract while keeping all historical v1 files byte-for-byte unchanged. The
rubric remains `2.0.0-beta.1`; this release does not claim rubric adoption,
repository attestation, or live scoring.

## Scope

1. Extend the beta pledge schema additively with explicit `supported`,
   `unsupported`, and `not_evaluable` states while retaining the legacy
   `supported` boolean for compatible consumers.
2. Bind each pledge to a stable adapter identity, normalized source schema,
   audited fixture, and deterministic SHA-256 mapping digest.
3. Add one actual frozen-snapshot fixture and one version-bound pledge for each
   of ClinicalTrials.gov, Dryad, EDI, Figshare, GEO, NASA, OpenAIRE, OpenNeuro,
   OSF, SRA, and Zenodo. These eleven repository labels cover the exact
   `76,402,788`-record baseline.
4. Map all 25 signals per repository. Count only exact decisions supported by
   retained fields and depositor or isolatable mixed provenance. Mark missing
   source capabilities `unsupported`; mark present but semantically inadequate
   or provenance-ambiguous fields `not_evaluable`.
5. Compute the fixed-denominator ceiling from supported signals. Unsupported
   and not-evaluable signals score zero.
6. Update the migration inventory and maintainer documentation without changing
   v1 files or presenting these community mappings as repository attestations.
7. Add an actual MIT license, bump the registry to `0.3.0`, and extend the
   dependency-free test suite to verify schema validity, hashes, adapter
   digests, status consistency, ceilings, and v1 immutability.

## Evidence boundary

- The initial release is bound to the audited frozen normalized `records`
  shape, not to every field available in a repository's live API today.
- Views, downloads, citations, derivatives, and mentions remain unscored
  outcomes.
- A false default is not evidence that a record failed a signal unless the
  transformation preserved a conclusive native observation.
- Repository documentation establishes native field meaning; committed
  fixtures establish what the scoring snapshot retained.
- Later raw-data enrichment can increase adapter support without changing the
  `2.0.0-beta.1` rubric semantics.

## Verification

- Parse and schema-check the example and all eleven pledges.
- Recompute canonical JSON SHA-256 digests for the source schema, fixtures, and
  adapter mappings.
- Confirm each pledge has exactly 25 terminal support states and a correct
  ceiling.
- Recompute every recorded v1 hash and confirm no legacy file changed.
- Run `python -m unittest discover -s tests -v`.

## Parity verification result

The frozen mapping contains 45 explicit `not_evaluable` decisions. They are
preserved independently from `unsupported` mappings, while ceilings continue
to count only versioned executable rules. The registry pins every repository's
mapping digest, supported rule map, and not-evaluable partition so standalone
release tests fail if either package drifts. All eleven ceiling objects are
marked verified only after this cross-package mapping parity check.

Completed locally on 2026-07-14:

- all 11 pledge files partition their 25 signals exactly, totaling 35
  `supported`, 45 `not_evaluable`, and 195 `unsupported` mappings;
- 16 registry tests with 168 subtests passed;
- repository-wide Ruff lint and format checks passed; and
- `git diff --check` passed.
