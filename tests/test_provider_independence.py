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
            "AI-Agnostic", "Provider-Agnostic", "Local-First", "Capability-first design",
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
        self.assertEqual(schema["properties"]["executionBoundary"]["const"], "local")
        required = set(schema["required"])
        self.assertTrue({
            "executionBoundary", "adapterId", "capabilityIds", "ownerSystem",
            "implementationKind", "implementationFeatures", "providerDependency",
            "authorization", "credentials", "network", "portability", "failureBehavior",
        }.issubset(required))
        self.assertEqual(schema["properties"]["implementationKind"]["enum"],
                         ["deterministic", "non-ai", "ai", "hybrid"])
        self.assertEqual(schema["properties"]["providerDependency"]["properties"]["kind"]["enum"],
                         ["none", "local-resource"])
        self.assertEqual(schema["properties"]["network"]["properties"]["required"]["const"], False)
        self.assertEqual(schema["properties"]["network"]["properties"]["egressPolicy"]["const"], "none")

    def test_schema_patterns_accept_canonical_local_identifiers(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertRegex("rsl.local.adapter", schema["properties"]["adapterId"]["pattern"])
        self.assertRegex("text.summarization", schema["properties"]["capabilityIds"]["items"]["pattern"])
        self.assertRegex("1.2.0", schema["properties"]["contractVersion"]["pattern"])
        self.assertNotRegex("rsl/remote", schema["properties"]["adapterId"]["pattern"])
        self.assertNotRegex("provider:cloud", schema["properties"]["providerDependency"]["properties"]["providerReference"]["pattern"])
        self.assertRegex(
            "local:apple.keychain",
            schema["properties"]["providerDependency"]["properties"]["providerReference"]["pattern"],
        )

    def test_assurance_schema_requires_g10(self):
        schema = json.loads(ASSURANCE_SCHEMA.read_text(encoding="utf-8"))
        self.assertIn("G-10", schema["properties"]["records"]["items"]["properties"]["id"]["enum"])
        self.assertGreaterEqual(schema["properties"]["records"]["minItems"], 4)

    def test_schema_enforces_local_credential_and_portability_consistency(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        credentials = schema["properties"]["credentials"]["properties"]
        self.assertEqual(credentials["mode"]["const"], "none")
        self.assertEqual(credentials["secretReferences"]["maxItems"], 0)
        portability_rules = schema["properties"]["portability"]["allOf"]
        self.assertEqual(len(portability_rules), 1)
        self.assertEqual(portability_rules[0]["then"]["properties"]["formats"]["minItems"], 1)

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
        self.assertIn("providerreference", schema_text)
        self.assertIn("secretreferences", schema_text)

    def test_provider_identity_is_not_a_capability_identity(self):
        schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
        self.assertNotIn("providerReference", schema["properties"])
        self.assertNotIn("providerId", schema["properties"])
        self.assertIn("providerDependency", schema["properties"])

    def test_adr_records_local_ai_and_provider_independence(self):
        content = ADR.read_text(encoding="utf-8")
        self.assertIn("AI-Agnostic", content)
        self.assertIn("Provider-Agnostic", content)
        self.assertIn("model lock-in", content)
        self.assertIn("deterministic fakes", content)
        self.assertIn("Cloud, remote execution, network transports", content)


if __name__ == "__main__":
    unittest.main()
