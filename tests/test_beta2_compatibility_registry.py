from __future__ import annotations

from pathlib import Path
import unittest
from typing import Any

from test_registry import canonical_json_sha256, load_json, schema_errors, signal_ids


ROOT = Path(__file__).resolve().parents[1]
BETA2_RUBRIC_PATH = ROOT / "contracts" / "share-rubric-2.0.0-beta.2.json"
BETA2_POLICY_PATH = ROOT / "contracts" / "rich-reharvest-policies-2.0.0.json"
INTERPRETABILITY_PATH = ROOT / "contracts" / "share2-interpretability-map-1.0.0.json"
BETA2_SCHEMA_PATH = ROOT / "schema" / "pledge-v2.0.0-beta.2.json"
BETA2_PLEDGE_DIR = ROOT / "pledges" / "v2.0.0-beta.2"
BETA2_FIXTURE_DIR = ROOT / "fixtures" / "v2.0.0-beta.2"
BETA2_MIGRATION_PATH = ROOT / "migration" / "share-2.0.0-beta.2-status.json"
RELEASE_VERSION = "0.6.0"
IMPLEMENTATION_COMMIT = "d7d774e16f27a9274b83cee44e8fe8a233ace571"
OUTCOME_FIELDS = {"views", "downloads", "citations", "derivatives", "mentions"}


def mapping_digest(pledge: dict[str, Any]) -> str:
    projection = {
        "adapter_id": pledge["adapter"]["id"],
        "adapter_version": pledge["adapter"]["version"],
        "repository_id": pledge["repository"]["id"],
        "rubric_version": pledge["pledge_version"],
        "signals": {
            signal_id: {
                key: mapping[key]
                for key in (
                    "field",
                    "rule",
                    "support_status",
                    "form_ids",
                    "field_forms",
                    "source_completeness",
                )
            }
            for signal_id, mapping in pledge["signals"].items()
        },
    }
    return canonical_json_sha256(projection)


def approved_forms_by_signal(interpretability: dict[str, Any]) -> dict[str, set[str]]:
    return {
        rule["signal_id"]: {form["id"] for form in rule["forms"]}
        for rule in interpretability["map"]["rules"]
    }


class Beta2CompatibilityRegistryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.rubric = load_json(BETA2_RUBRIC_PATH)
        cls.policy = load_json(BETA2_POLICY_PATH)
        cls.interpretability = load_json(INTERPRETABILITY_PATH)
        cls.schema = load_json(BETA2_SCHEMA_PATH)
        cls.migration = load_json(BETA2_MIGRATION_PATH)
        cls.signal_ids = signal_ids(cls.rubric)
        cls.policy_repos = {
            item["adapter_repository_id"]: item
            for item in cls.policy["repositories"]
        }
        cls.pledges = {
            path.stem: load_json(path)
            for path in sorted(BETA2_PLEDGE_DIR.glob("*.json"))
        }
        cls.fixtures = {
            path.stem: load_json(path)
            for path in sorted(BETA2_FIXTURE_DIR.glob("*.json"))
        }
        cls.approved_forms = approved_forms_by_signal(cls.interpretability)

    def test_beta2_contract_identity_is_medium_broad(self) -> None:
        self.assertEqual("2.0.0-beta.2", self.rubric["contract"]["version"])
        self.assertEqual("validated_candidate", self.rubric["contract"]["status"])
        self.assertEqual(
            "medium-broad",
            self.rubric["contract"]["interpretability"]["profile"],
        )
        self.assertEqual(
            "repository-native anyOf equivalence with evidence receipts",
            self.rubric["contract"]["interpretability"]["mechanism"],
        )
        self.assertEqual(
            "2.0.0-beta.2",
            self.policy["policy_contract"]["rubric_version"],
        )
        self.assertEqual(
            "0.6.0",
            self.policy["policy_contract"]["implementation_version"],
        )
        self.assertEqual(
            "0.4.0",
            self.policy["policy_contract"]["score_release_version"],
        )
        self.assertEqual(25, len(self.signal_ids))
        self.assertEqual(25, self.policy["policy_contract"]["fixed_denominator"])
        self.assertEqual(
            OUTCOME_FIELDS,
            set(self.policy["global_policy"]["outcome_fields_never_scored"]),
        )

    def test_beta2_schema_and_inventory_cover_all_policy_repositories(self) -> None:
        self.assertEqual(set(self.policy_repos), set(self.pledges))
        self.assertEqual(set(self.policy_repos), set(self.fixtures))
        self.assertEqual(self.signal_ids, self.schema["properties"]["signals"]["required"])
        self.assertEqual(
            set(self.signal_ids),
            set(self.schema["properties"]["signals"]["properties"]),
        )
        self.assertFalse(self.schema["additionalProperties"])
        self.assertEqual(
            f"https://raw.githubusercontent.com/ConductScience-Foundation/share-pledges/v{RELEASE_VERSION}/schema/pledge-v2.0.0-beta.2.json",
            self.schema["$id"],
        )

    def test_beta2_pledges_validate_against_schema(self) -> None:
        for repository_id, pledge in self.pledges.items():
            with self.subTest(repository=repository_id):
                errors = schema_errors(pledge, self.schema, self.schema)
                self.assertEqual([], errors, "\n".join(errors))

    def test_policy_partitions_and_ceilings_are_exact(self) -> None:
        for repository_id, repo_policy in self.policy_repos.items():
            pledge = self.pledges[repository_id]
            fixture = self.fixtures[repository_id]
            with self.subTest(repository=repository_id):
                supported = repo_policy["supported_signals"]
                not_evaluable = repo_policy["always_not_evaluable_signals"]
                unsupported = repo_policy["unsupported_signals"]
                self.assertEqual(
                    sorted(self.signal_ids),
                    sorted(supported + not_evaluable + unsupported),
                )
                self.assertEqual(
                    supported,
                    pledge["ceiling"]["supported_signal_ids"],
                )
                self.assertEqual(
                    len(supported),
                    pledge["ceiling"]["supported_signal_count"],
                )
                self.assertEqual(
                    len(supported) * 4,
                    pledge["ceiling"]["max_possible_score"],
                )
                self.assertEqual(
                    repo_policy["support_ceiling"],
                    pledge["ceiling"]["max_possible_score"],
                )
                self.assertEqual(supported, fixture["captured_signal_ids"])
                self.assertEqual(not_evaluable, fixture["not_evaluable_signal_ids"])
                self.assertEqual(unsupported, fixture["unsupported_signal_ids"])
                for signal_id, mapping in pledge["signals"].items():
                    if signal_id in supported:
                        self.assertTrue(mapping["supported"])
                        self.assertEqual("supported", mapping["support_status"])
                    elif signal_id in not_evaluable:
                        self.assertFalse(mapping["supported"])
                        self.assertEqual("not_evaluable", mapping["support_status"])
                    else:
                        self.assertFalse(mapping["supported"])
                        self.assertEqual("unsupported", mapping["support_status"])

    def test_supported_forms_are_approved_and_outcome_blind(self) -> None:
        for repository_id, pledge in self.pledges.items():
            with self.subTest(repository=repository_id):
                for signal_id, mapping in pledge["signals"].items():
                    if not mapping["supported"]:
                        self.assertEqual([], mapping["form_ids"])
                        self.assertEqual({}, mapping["field_forms"])
                        continue
                    self.assertTrue(mapping["form_ids"])
                    self.assertTrue(
                        set(mapping["form_ids"]).issubset(
                            self.approved_forms[signal_id]
                        )
                    )
                    for field, forms in mapping["field_forms"].items():
                        self.assertNotIn(field, OUTCOME_FIELDS)
                        self.assertTrue(set(forms).issubset(mapping["form_ids"]))
                    self.assertTrue(mapping["evidence_required"])
                    self.assertTrue(
                        any(
                            evidence["kind"] == "interpretability_map"
                            for evidence in mapping["evidence"]
                        )
                    )

    def test_fixture_and_mapping_digests_are_stable(self) -> None:
        for repository_id, pledge in self.pledges.items():
            with self.subTest(repository=repository_id):
                fixture = self.fixtures[repository_id]
                self.assertEqual(
                    canonical_json_sha256(fixture),
                    pledge["adapter"]["fixture"]["sha256"],
                )
                self.assertEqual(
                    mapping_digest(pledge),
                    pledge["adapter"]["mapping_digest"]["value"],
                )

    def test_expected_beta2_policy_effects_are_visible(self) -> None:
        self.assertEqual(76, self.pledges["zenodo"]["ceiling"]["max_possible_score"])
        self.assertEqual(80, self.pledges["osf"]["ceiling"]["max_possible_score"])
        self.assertEqual(84, self.pledges["figshare"]["ceiling"]["max_possible_score"])
        self.assertEqual(
            "supported",
            self.pledges["zenodo"]["signals"]["R1"]["support_status"],
        )
        self.assertIn(
            "R1.readme",
            self.pledges["zenodo"]["signals"]["R1"]["form_ids"],
        )
        self.assertEqual(
            "not_evaluable",
            self.pledges["openaire"]["signals"]["H5"]["support_status"],
        )
        self.assertEqual(
            "medium-broad-audited-binary-v1",
            self.fixtures["figshare"]["scorer_profile"],
        )

    def test_beta2_migration_summarizes_the_registry_release(self) -> None:
        self.assertEqual(RELEASE_VERSION, self.migration["registry_version"])
        self.assertEqual("2.0.0-beta.2", self.migration["rubric_version"])
        self.assertEqual("0.5.0", self.migration["previous_registry_version"])
        self.assertEqual(
            IMPLEMENTATION_COMMIT,
            self.migration["implementation_commit"],
        )
        self.assertEqual(11, self.migration["summary"]["repository_labels"])
        self.assertEqual(
            sum(
                len(repo_policy["supported_signals"])
                for repo_policy in self.policy_repos.values()
            ),
            self.migration["summary"]["supported_signal_instances"],
        )
        self.assertEqual(
            sorted(OUTCOME_FIELDS),
            sorted(self.migration["summary"]["outcome_fields_unscored"]),
        )

    def test_builder_is_deterministic_for_current_artifacts(self) -> None:
        before = {
            str(path.relative_to(ROOT)): path.read_text(encoding="utf-8")
            for directory in (BETA2_PLEDGE_DIR, BETA2_FIXTURE_DIR)
            for path in sorted(directory.glob("*.json"))
        }
        before[str(BETA2_SCHEMA_PATH.relative_to(ROOT))] = BETA2_SCHEMA_PATH.read_text(
            encoding="utf-8"
        )
        before[str(BETA2_MIGRATION_PATH.relative_to(ROOT))] = (
            BETA2_MIGRATION_PATH.read_text(encoding="utf-8")
        )

        import subprocess

        subprocess.run(
            ["python", "scripts/build_beta2_compatibility_pledges.py"],
            cwd=ROOT,
            check=True,
        )
        after = {
            path: (ROOT / path).read_text(encoding="utf-8")
            for path in before
        }
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
