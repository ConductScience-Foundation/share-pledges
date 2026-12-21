from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path

from test_registry import schema_errors


ROOT = Path(__file__).resolve().parents[1]
CANDIDATE_DIR = ROOT / "candidates" / "conductscience-data"
PLEDGE_PATH = CANDIDATE_DIR / "pledge.json"
FIXTURE_PATH = CANDIDATE_DIR / "fixture.json"
PLEDGE_SCHEMA_PATH = ROOT / "schema" / "candidate-pledge-1.0.0.json"
FIXTURE_SCHEMA_PATH = ROOT / "schema" / "candidate-evidence-fixture-1.0.0.json"
BUILDER_PATH = ROOT / "scripts" / "build_conductscience_data_candidate.py"

SIGNAL_IDS = {
    "S1", "S2", "S3", "S4", "S5",
    "H1", "H2", "H3", "H4", "H5",
    "A1", "A2", "A3", "A4", "A5",
    "R1", "R2", "R3", "R4", "R5",
    "E1", "E2", "E3", "E4", "E5",
}
EXPECTED_CANDIDATE = {
    "H5", "A1", "A2", "A3", "A4", "A5",
    "R1", "R2", "R3", "R4", "R5", "E4",
}
EXPECTED_MISSING = SIGNAL_IDS - EXPECTED_CANDIDATE
SOURCE_COMMIT = "4d207d5afdcabc46c71c4e338573727c0032bbc6"


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def normalized_file_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()


def public_urls(value: object) -> list[str]:
    if isinstance(value, dict):
        return [url for item in value.values() for url in public_urls(item)]
    if isinstance(value, list):
        return [url for item in value for url in public_urls(item)]
    if isinstance(value, str) and value.startswith("https://"):
        return [value]
    return []


class ConductScienceDataCandidateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.pledge = load_json(PLEDGE_PATH)
        cls.fixture = load_json(FIXTURE_PATH)
        cls.pledge_schema = load_json(PLEDGE_SCHEMA_PATH)
        cls.fixture_schema = load_json(FIXTURE_SCHEMA_PATH)

    def test_release_identity_and_strict_schema_urls(self) -> None:
        self.assertEqual("0.8.0", (ROOT / "VERSION").read_text().strip())
        self.assertEqual("0.8.0", self.pledge["registryVersion"])
        self.assertEqual("1.0.0", self.pledge["candidatePledgeVersion"])
        self.assertEqual("draft", self.pledge["status"])
        self.assertEqual(self.pledge_schema["$id"], self.pledge["$schema"])
        self.assertEqual(self.fixture_schema["$id"], self.fixture["$schema"])
        self.assertFalse(self.pledge_schema["additionalProperties"])
        self.assertFalse(self.fixture_schema["additionalProperties"])
        self.assertEqual(
            set(self.pledge_schema["required"]),
            set(self.pledge),
        )
        self.assertEqual(
            set(self.fixture_schema["required"]),
            set(self.fixture),
        )

    def test_candidate_artifacts_validate_against_their_public_schemas(self) -> None:
        self.assertEqual(
            [],
            schema_errors(self.pledge, self.pledge_schema, self.pledge_schema),
        )
        self.assertEqual(
            [],
            schema_errors(self.fixture, self.fixture_schema, self.fixture_schema),
        )

    def test_candidate_and_missing_evidence_partition_all_25_signals(self) -> None:
        pledge_candidate = set(
            self.pledge["signalEvidence"]["candidateEvidenceSignalIds"]
        )
        pledge_missing = set(
            self.pledge["signalEvidence"]["missingEvidenceSignalIds"]
        )
        fixture_candidate = set(self.fixture["signals"]["candidateEvidence"])
        fixture_missing = set(self.fixture["signals"]["missingEvidence"])
        self.assertEqual(EXPECTED_CANDIDATE, pledge_candidate)
        self.assertEqual(EXPECTED_MISSING, pledge_missing)
        self.assertEqual(pledge_candidate, fixture_candidate)
        self.assertEqual(pledge_missing, fixture_missing)
        self.assertFalse(pledge_candidate & pledge_missing)
        self.assertEqual(SIGNAL_IDS, pledge_candidate | pledge_missing)
        self.assertEqual(25, self.pledge["signalEvidence"]["denominator"])
        self.assertFalse(self.fixture["signals"]["terminalScoreStatusesAssigned"])
        self.assertIn("Candidate evidence only", self.pledge["signalEvidence"]["meaning"])

    def test_adapter_and_fixture_are_bound_to_immutable_public_artifacts(self) -> None:
        for artifact in (self.pledge["adapter"], self.pledge["evidenceFixture"]):
            with self.subTest(artifact=artifact["name"]):
                self.assertEqual(SOURCE_COMMIT, artifact["sourceCommit"])
                self.assertIn(f"/{SOURCE_COMMIT}/", artifact["sourceUrl"])
                self.assertRegex(artifact["rawSha256"], r"^[a-f0-9]{64}$")
                self.assertRegex(artifact["canonicalSha256"], r"^[a-f0-9]{64}$")
                self.assertNotRegex(artifact["sourceUrl"], r"/(?:main|master)/")
                self.assertEqual("private", artifact["sourceVisibility"])
                self.assertEqual("pending_release", artifact["publicMirrorStatus"])
                self.assertTrue(
                    artifact["publicMirrorUrl"].startswith(
                        "https://sharescore.org/contracts/conductscience-data/"
                    )
                )
        self.assertEqual(
            self.pledge["adapter"]["canonicalSha256"],
            self.fixture["adapter"]["sha256"],
        )
        self.assertFalse(self.fixture["adapter"]["computesScores"])
        self.assertEqual(
            "37aa3d18770b373739191efc3cb6ab5f156329de0ff18e145d5a47b446ee65ea",
            self.fixture["sourceSnapshot"]["sha256"],
        )

    def test_candidate_cannot_be_mistaken_for_a_production_score(self) -> None:
        admission = self.pledge["productionAdmission"]
        self.assertFalse(admission["admitted"])
        self.assertFalse(admission["productionUniverseChanged"])
        self.assertGreaterEqual(len(admission["blockingEvidence"]), 4)
        self.assertIsNone(self.pledge["scoreRelease"])
        self.assertEqual(
            "pilot_fixture_not_publicly_deployed",
            self.pledge["repository"]["deploymentStatus"],
        )
        self.assertFalse(self.pledge["attestation"]["independentlyVerified"])
        self.assertEqual("private", self.pledge["publication"]["registrySourceVisibility"])
        self.assertEqual("pending_release", self.pledge["publication"]["publicMirrorStatus"])
        self.assertTrue(
            any("not publicly deployed" in item for item in self.fixture["limitations"])
        )

    def test_common_operation_and_metric_scope_are_machine_readable(self) -> None:
        disclosure = self.pledge["disclosure"]
        self.assertEqual("ConductScience", disclosure["repositoryOperator"])
        self.assertEqual("ConductScience", disclosure["sharescoreOperator"])
        self.assertEqual("ConductScience Foundation", disclosure["registryPublisher"])
        self.assertTrue(disclosure["commonOperation"])
        self.assertIn("not scientific correctness", disclosure["scope"])
        self.assertIn("not an independent third-party rating", disclosure["conflict"])
        self.assertIn("https://conductscience.org/data", disclosure["conflict"])
        self.assertIn("10.55157/csd.*", disclosure["conflict"])
        self.assertIn("https://conductscience.org/metrics", disclosure["conflict"])
        self.assertEqual("operator_authored", self.pledge["attestation"]["status"])

    def test_frozen_production_registry_is_not_expanded(self) -> None:
        production_pledges = sorted(
            (ROOT / "pledges" / "v2.0.0-beta.2").glob("*.json")
        )
        production_fixtures = sorted(
            (ROOT / "fixtures" / "v2.0.0-beta.2").glob("*.json")
        )
        migration = load_json(ROOT / "migration" / "share-2.0.0-beta.2-status.json")
        self.assertEqual(11, len(production_pledges))
        self.assertEqual(11, len(production_fixtures))
        self.assertNotIn("conductscience-data", {path.stem for path in production_pledges})
        self.assertEqual(11, migration["summary"]["repository_labels"])
        self.assertEqual(76_402_788, migration["baseline"]["record_count"])

    def test_self_references_are_release_or_commit_pinned(self) -> None:
        for path in [PLEDGE_PATH, FIXTURE_PATH, PLEDGE_SCHEMA_PATH, FIXTURE_SCHEMA_PATH]:
            content = path.read_text(encoding="utf-8")
            with self.subTest(path=path.relative_to(ROOT)):
                self.assertNotRegex(
                    content,
                    r"(?:raw\.githubusercontent\.com|github\.com)/[^\s]+/(?:main|master)/",
                )
                self.assertNotRegex(content, r"[A-Za-z]:\\(?:Users|projects)\\")
                urls = public_urls(load_json(path))
                self.assertTrue(urls)
                self.assertTrue(
                    all(
                        "/v0.8.0/" in url
                        or f"/{SOURCE_COMMIT}/" in url
                        or url.startswith("https://conductscience.org/")
                        or url.startswith("https://data.conductscience.org")
                        or url.startswith("https://sharescore.org/contracts/")
                        or url == "https://json-schema.org/draft/2020-12/schema"
                        for url in urls
                    )
                )

    def test_builder_check_and_rebuild_are_deterministic(self) -> None:
        subprocess.run(
            [sys.executable, str(BUILDER_PATH), "--check"],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        before = {
            path: normalized_file_sha256(path)
            for path in (PLEDGE_PATH, FIXTURE_PATH)
        }
        subprocess.run(
            [sys.executable, str(BUILDER_PATH)],
            cwd=ROOT,
            check=True,
            capture_output=True,
            text=True,
        )
        after = {
            path: normalized_file_sha256(path)
            for path in (PLEDGE_PATH, FIXTURE_PATH)
        }
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
