import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
STANDARD = ROOT / "docs/standards/provider-independence-standard.md"
SCHEMA = ROOT / "docs/standards/provider-adapter-contract.schema.json"
ADR = ROOT / "docs/governance/decisions/ADR-0001-provider-independence.md"
ASSURANCE_SCHEMA = ROOT / "docs/governance/assurance-register.schema.json"


class AIAndProviderIndependenceArtifactTests(unittest.TestCase):
    def test_standard_defines_local_ai_and_provider_independence(self):
        content = STANDARD.read_text(encoding="utf-8")
        required_phrases = (
            "AI-Agnostic", "Provider-Agnostic", "Local-First", "RSL Platform Capability Architecture (RPCA)", "Capability-first design",
            "model family", "deterministic", "non-AI",
            "Accessibility and Inclusion with Privacy by Default",
            "Human First. Privacy By Default. Technology Adapters.",
            "iRiel AI remains an independent Personal Intelligence Environment",
            "Cloud execution, remote processing, network-backed adapters",
        )
        for phrase in required_phrases:
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, content)

    def test_standard_prohibits_model_vendor_and_network_coupling_in_core(self):
        content = STANDARD.read_text(encoding="utf-8")
        self.assertIn("MUST NOT contain model names", content)
        self.assertIn("Operating-system frameworks", content)
        self.assertIn("Cloud, remote processing, network transports", content)
        self.assertIn("The core MUST NOT depend on a specific model", content)

    def test_schema_is_closed_and_requires_local_capability_descriptor(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertEqual(schema["$schema"], "https://json-schema.org/draft/2020-12/schema")
        self.assertEqual(schema["type"], "object")
        self.assertIs(schema["additionalProperties"], False)
        self.assertEqual(schema["properties"]["schemaVersion"]["const"], "1.2.0")
        self.assertEqual(schema["properties"]["locality"]["const"], "local")
        required = set(schema["required"])
        self.assertTrue({
            "schemaVersion", "adapterId", "capabilityIds", "contractVersion",
            "implementationKind", "features", "priority", "locality", "enabled",
        }.issubset(required))
        self.assertEqual(schema["properties"]["implementationKind"]["enum"],
                         ["deterministic", "non-ai", "ai", "hybrid"])
        self.assertEqual(
            set(schema["properties"]["features"]["required"]),
            {"modalities", "streaming", "structuredOutput", "cancellation", "toolInvocation"},
        )

    def test_schema_patterns_accept_canonical_local_identifiers(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertRegex("rsl.local.adapter", schema["properties"]["adapterId"]["pattern"])
        self.assertRegex("text.summarization", schema["properties"]["capabilityIds"]["items"]["pattern"])
        self.assertRegex("1.2.0", schema["properties"]["contractVersion"]["pattern"])
        self.assertNotRegex("rsl/remote", schema["properties"]["adapterId"]["pattern"])

    def test_schema_excludes_cloud_and_network_configuration(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertIs(schema["additionalProperties"], False)
        for prohibited in ("network", "endpoint", "provider", "credentials", "secretReferences", "cloud"):
            with self.subTest(prohibited=prohibited):
                self.assertNotIn(prohibited, schema["properties"])

    def test_schema_has_no_model_identifier_or_secret_value_fields(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        schema_text = json.dumps(schema).lower()
        forbidden_fields = (
            '"modelname"', '"modelid"', '"modelversion"', '"secretvalue"',
            '"privatekey"', '"accesstoken"', '"password"',
        )
        for field in forbidden_fields:
            with self.subTest(field=field):
                self.assertNotIn(field, schema_text)

    def test_assurance_schema_requires_g10(self):
        schema = json.loads(ASSURANCE_SCHEMA.read_text(encoding="utf-8"))
        self.assertIn("G-10", schema["properties"]["records"]["items"]["properties"]["id"]["enum"])
        self.assertGreaterEqual(schema["properties"]["records"]["minItems"], 4)

    def test_provider_identity_is_not_a_capability_identity(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertNotIn("providerReference", schema["properties"])
        self.assertNotIn("providerId", schema["properties"])
        self.assertNotIn("providerDependency", schema["properties"])

    def test_adr_records_local_ai_and_provider_independence(self):
        content = ADR.read_text(encoding="utf-8")
        self.assertIn("RSL Platform Capability Architecture (RPCA)", content)
        self.assertIn("AI-Agnostic", content)
        self.assertIn("Provider-Agnostic", content)
        self.assertIn("model lock-in", content)
        self.assertIn("deterministic fakes", content)
        self.assertIn("Cloud, remote execution, network transports", content)


if __name__ == "__main__":
    unittest.main()
