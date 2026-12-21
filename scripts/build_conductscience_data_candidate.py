#!/usr/bin/env python3
"""Build the ConductScience Data pre-production candidate pledge.

The builder is deliberately offline. It projects immutable, commit-pinned
ShareScore adapter identities into strict registry artifacts and never fetches,
scores, publishes, or admits a repository into a score release.
"""

from __future__ import annotations

import argparse
import json
import os
import tempfile
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
OUTPUT_DIR = ROOT / "candidates" / "conductscience-data"
PLEDGE_PATH = OUTPUT_DIR / "pledge.json"
FIXTURE_PATH = OUTPUT_DIR / "fixture.json"

REGISTRY_VERSION = "0.8.0"
CANDIDATE_PLEDGE_VERSION = "1.0.0"
RUBRIC_VERSION = "2.0.0-beta.2"
RUBRIC_SHA256 = "18a7ad85ce8e31cee4d5a9d1b8149bb3a41eea6c82e60eb3cf9cc5a0cd156779"
SHARESCORE_COMMIT = "4d207d5afdcabc46c71c4e338573727c0032bbc6"
SHARESCORE_RAW = (
    "https://raw.githubusercontent.com/ShuhanCS/sharescore/"
    f"{SHARESCORE_COMMIT}/integrations/conductscience-data/"
)
PUBLIC_MIRROR_ROOT = "https://sharescore.org/contracts/conductscience-data/"
PLEDGE_SCHEMA_URL = PUBLIC_MIRROR_ROOT + "candidate-pledge-1.0.0.schema.json"
FIXTURE_SCHEMA_URL = (
    PUBLIC_MIRROR_ROOT + "candidate-evidence-fixture-1.0.0.schema.json"
)
RUBRIC_MANIFEST_URL = (
    "https://sharescore.org/contracts/share-rubric-2.0.0-beta.2.json"
)

SIGNAL_IDS = [
    "S1", "S2", "S3", "S4", "S5",
    "H1", "H2", "H3", "H4", "H5",
    "A1", "A2", "A3", "A4", "A5",
    "R1", "R2", "R3", "R4", "R5",
    "E1", "E2", "E3", "E4", "E5",
]
CANDIDATE_EVIDENCE_SIGNAL_IDS = [
    "H5", "A1", "A2", "A3", "A4", "A5",
    "R1", "R2", "R3", "R4", "R5", "E4",
]
MISSING_EVIDENCE_SIGNAL_IDS = [
    signal_id
    for signal_id in SIGNAL_IDS
    if signal_id not in CANDIDATE_EVIDENCE_SIGNAL_IDS
]

ADAPTER_MAPPING_RAW_SHA256 = (
    "55adaf1ee7341c2ada484f5fb8427dfc2faed35cb8e248c2e922fa610cf64717"
)
ADAPTER_MAPPING_CANONICAL_SHA256 = (
    "f7e217e9fb4879e268428132ec4a7b9901c4649d45c3049129ea78268ddbf800"
)
ADAPTER_FIXTURE_RAW_SHA256 = (
    "517dbf85d3fa4b2ff7c9db7b561e3264f3a4e5b8cf41c233a72266825aa33f0b"
)
ADAPTER_FIXTURE_CANONICAL_SHA256 = (
    "57e5d6b8a144033ecd46d85c6931a1d0cd28e29856cff32f41f73719bb75eda9"
)
SOURCE_SNAPSHOT_SHA256 = (
    "37aa3d18770b373739191efc3cb6ab5f156329de0ff18e145d5a47b446ee65ea"
)


def build_fixture() -> dict[str, Any]:
    return {
        "$schema": FIXTURE_SCHEMA_URL,
        "fixtureVersion": "1.0.0",
        "repositoryId": "conductscience-data",
        "sourceRecord": {
            "id": "x3qr8-40733",
            "version": 2,
            "url": "https://data.conductscience.org/api/records/x3qr8-40733",
            "fixtureStatus": "normalized_from_local_spike_not_publicly_deployed",
        },
        "sourceSnapshot": {
            "ref": (
                "https://data.conductscience.org/api/records/"
                "x3qr8-40733#version=2"
            ),
            "sha256": SOURCE_SNAPSHOT_SHA256,
            "retrievedAt": "2026-07-29T23:16:32Z",
        },
        "adapter": {
            "name": "conductscience-data-public-record",
            "version": "0.1.0",
            "sha256": ADAPTER_MAPPING_CANONICAL_SHA256,
            "computesScores": False,
        },
        "signals": {
            "candidateEvidence": CANDIDATE_EVIDENCE_SIGNAL_IDS,
            "missingEvidence": MISSING_EVIDENCE_SIGNAL_IDS,
            "terminalScoreStatusesAssigned": False,
        },
        "limitations": [
            "Candidate evidence is not a score and does not prove that any SHARE signal passes.",
            "The source fixture came from a local Invenio foundation spike and is not publicly deployed.",
            "The source record has no registered dataset DOI or verified preservation receipt.",
            "The deployed ShareScore scorer must independently harvest the public record before production admission.",
        ],
    }


def versioned_artifact(
    *,
    name: str,
    version: str,
    relative_url: str,
    public_filename: str,
    raw_sha256: str,
    canonical_sha256: str,
) -> dict[str, str]:
    return {
        "name": name,
        "version": version,
        "sourceCommit": SHARESCORE_COMMIT,
        "sourceUrl": SHARESCORE_RAW + relative_url,
        "sourceVisibility": "private",
        "publicMirrorUrl": PUBLIC_MIRROR_ROOT + public_filename,
        "publicMirrorStatus": "pending_release",
        "rawSha256": raw_sha256,
        "canonicalSha256": canonical_sha256,
    }


def build_pledge() -> dict[str, Any]:
    return {
        "$schema": PLEDGE_SCHEMA_URL,
        "candidatePledgeVersion": CANDIDATE_PLEDGE_VERSION,
        "registryVersion": REGISTRY_VERSION,
        "status": "draft",
        "repository": {
            "id": "conductscience-data",
            "name": "ConductScience Data",
            "operator": "ConductScience",
            "publicOrigin": "https://data.conductscience.org",
            "deploymentStatus": "pilot_fixture_not_publicly_deployed",
        },
        "rubric": {
            "publicShareVersion": "2.0",
            "rubricVersion": RUBRIC_VERSION,
            "semanticContractSha256": RUBRIC_SHA256,
            "manifestUrl": RUBRIC_MANIFEST_URL,
        },
        "adapter": versioned_artifact(
            name="conductscience-data-public-record-mapping",
            version="0.1.0",
            relative_url=(
                "mappings/conductscience-data-public-record-1.0.0.json"
            ),
            public_filename="adapter-mapping-0.1.0.json",
            raw_sha256=ADAPTER_MAPPING_RAW_SHA256,
            canonical_sha256=ADAPTER_MAPPING_CANONICAL_SHA256,
        ),
        "evidenceFixture": versioned_artifact(
            name="conductscience-data-expected-adapter-snapshot",
            version="1.0.0",
            relative_url="fixtures/expected-adapter-snapshot-1.0.0.json",
            public_filename="expected-adapter-snapshot-1.0.0.json",
            raw_sha256=ADAPTER_FIXTURE_RAW_SHA256,
            canonical_sha256=ADAPTER_FIXTURE_CANONICAL_SHA256,
        ),
        "signalEvidence": {
            "denominator": 25,
            "candidateEvidenceSignalIds": CANDIDATE_EVIDENCE_SIGNAL_IDS,
            "missingEvidenceSignalIds": MISSING_EVIDENCE_SIGNAL_IDS,
            "meaning": (
                "Candidate evidence only; the deployed ShareScore scorer decides "
                "support, signal status, and points."
            ),
        },
        "attestation": {
            "status": "operator_authored",
            "source": (
                "ConductScience product specification and local foundation spike"
            ),
            "independentlyVerified": False,
        },
        "publication": {
            "registrySourceVisibility": "private",
            "publicMirrorBaseUrl": PUBLIC_MIRROR_ROOT,
            "publicMirrorStatus": "pending_release",
        },
        "productionAdmission": {
            "admitted": False,
            "productionUniverseChanged": False,
            "blockingEvidence": [
                "Public ConductScience Data API and landing page are not deployed.",
                "Public file download and object-storage delivery are not verified.",
                "No immutable ShareScore score-release receipt exists.",
                "Dataset DOI and preservation evidence are not verified.",
                "The adapter, fixture, and pledge do not yet have an unauthenticated public mirror.",
            ],
        },
        "scoreRelease": None,
        "disclosure": {
            "repositoryOperator": "ConductScience",
            "sharescoreOperator": "ConductScience",
            "registryPublisher": "ConductScience Foundation",
            "commonOperation": True,
            "scope": (
                "ShareScore evaluates data-sharing quality and reuse-readiness, "
                "not scientific correctness."
            ),
            "conflict": (
                "ConductScience operates ConductScience Data "
                "(https://conductscience.org/data, DOI prefix 10.55157/csd.*), "
                "ShareScore, and ConductScience.org Metrics "
                "(https://conductscience.org/metrics); this operator-authored "
                "pledge is not an independent third-party rating."
            ),
        },
        "metadata": {
            "createdOn": "2026-07-30",
            "updatedOn": "2026-12-21",
            "maintainer": "ConductScience / ShareScore engineering",
            "notes": [
                "Registry 0.6.0 production pledges (11 repository labels, 76,402,788 records) and registry 0.7.0 CCDI Data Catalog collection pledge (450 records) remain unchanged.",
                "ConductScience Data live repository deposits resolve at https://conductscience.org/data under DataCite prefix 10.55157/csd.* with 6-layer metascoring and SHARE 2.0 (CS-STD-002) verification at https://conductscience.org/metrics.",
                "The candidate is excluded from comparisons until a public harvest and immutable score receipt pass release gates.",
                "The registry publisher field records current repository provenance and does not redefine other foundation activities.",
                "Private GitHub source identities are immutable maintainer provenance, not evidence of public accessibility.",
            ],
        },
    }


def serialized(value: Any) -> str:
    return json.dumps(value, ensure_ascii=False, indent=2) + "\n"


def write_json_atomic(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path: Path | None = None
    try:
        with tempfile.NamedTemporaryFile(
            mode="w",
            encoding="utf-8",
            newline="\n",
            dir=path.parent,
            prefix=f".{path.name}.",
            suffix=".tmp",
            delete=False,
        ) as handle:
            temporary_path = Path(handle.name)
            handle.write(serialized(value))
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(temporary_path, path)
    finally:
        if temporary_path is not None and temporary_path.exists():
            temporary_path.unlink()


def assert_partition() -> None:
    candidate = set(CANDIDATE_EVIDENCE_SIGNAL_IDS)
    missing = set(MISSING_EVIDENCE_SIGNAL_IDS)
    if candidate & missing or candidate | missing != set(SIGNAL_IDS):
        raise ValueError("Candidate and missing evidence must partition all 25 signals.")
    if len(SIGNAL_IDS) != 25 or len(set(SIGNAL_IDS)) != 25:
        raise ValueError("The SHARE signal denominator must contain 25 unique IDs.")


def check_file(path: Path, expected: Any) -> list[str]:
    if not path.is_file():
        return [f"missing generated artifact: {path.relative_to(ROOT)}"]
    try:
        actual = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        return [f"invalid generated artifact {path.relative_to(ROOT)}: {error}"]
    if actual != expected:
        return [f"generated artifact differs: {path.relative_to(ROOT)}"]
    return []


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--check",
        action="store_true",
        help="Validate checked-in artifacts without writing files.",
    )
    args = parser.parse_args()
    assert_partition()
    artifacts = {PLEDGE_PATH: build_pledge(), FIXTURE_PATH: build_fixture()}
    if args.check:
        errors = [error for path, value in artifacts.items() for error in check_file(path, value)]
        if errors:
            for error in errors:
                print(error)
            return 1
        print("ConductScience Data candidate pledge artifacts are deterministic.")
        return 0
    for path, value in artifacts.items():
        write_json_atomic(path, value)
        print(path.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
