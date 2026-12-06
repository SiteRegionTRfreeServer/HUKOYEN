import unittest
from validate_research_evidence import validate_document

class ResearchEvidenceTests(unittest.TestCase):
    def setUp(self):
        self.document = {
            "schema_version": 1,
            "sources": [{"id":"arm","title":"Arm bulletin","url":"https://developer.arm.com/security","publisher":"Arm","source_type":"vendor_advisory"}],
            "claims": [{"id":"claim-1","classification":"DOCUMENTED","statement":"A vendor advisory documents an erratum.","source_ids":["arm"],"target_evidence":False,"notes":"Not a target-device test."}]
        }

    def test_valid_document(self):
        self.assertEqual(validate_document(self.document), [])

    def test_unknown_source_is_rejected(self):
        self.document["claims"][0]["source_ids"] = ["missing"]
        self.assertTrue(any("unknown source id" in e for e in validate_document(self.document)))

    def test_confirmed_requires_target_evidence(self):
        self.document["claims"][0]["classification"] = "CONFIRMED"
        self.assertTrue(any("without target_evidence=true" in e for e in validate_document(self.document)))

    def test_non_https_source_is_rejected(self):
        self.document["sources"][0]["url"] = "http://example.org/advisory"
        self.assertTrue(any("HTTPS" in e for e in validate_document(self.document)))

    def test_duplicate_claim_id_is_rejected(self):
        self.document["claims"].append(dict(self.document["claims"][0]))
        self.assertTrue(any("duplicate claim id" in e for e in validate_document(self.document)))

    def test_invalid_classification_is_rejected(self):
        self.document["claims"][0]["classification"] = "EXPLOITABLE"
        self.assertTrue(any("invalid classification" in e for e in validate_document(self.document)))

if __name__ == "__main__":
    unittest.main()
