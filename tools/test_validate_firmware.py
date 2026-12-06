import unittest

from validate_firmware import validate_document


class FirmwareMatrixTests(unittest.TestCase):
    def test_unverified_record_is_valid_without_claiming_support(self):
        data = {"firmware": [{"version": "23.5.0", "status": "NOT_VERIFIED"}]}
        self.assertEqual(validate_document(data), [])

    def test_supported_record_without_evidence_is_rejected(self):
        data = {"firmware": [{
            "version": "23.5.0",
            "status": "SUPPORTED",
            "build_id": "test-build",
            "hardware": "test device",
            "test_date": "2026-12-06",
            "test_method": "controlled validation",
            "reviewer": "reviewer",
            "evidence": []
        }]}
        errors = validate_document(data)
        self.assertTrue(any("requires at least one evidence record" in e for e in errors))

    def test_supported_record_with_complete_evidence_passes_schema(self):
        data = {"firmware": [{
            "version": "test-only",
            "status": "SUPPORTED",
            "build_id": "test-build",
            "hardware": "test device",
            "test_date": "2026-12-06",
            "test_method": "controlled validation",
            "reviewer": "test reviewer",
            "evidence": [{
                "title": "Synthetic test evidence",
                "source": "https://example.org/evidence",
                "summary": "Synthetic fixture used only to test the validator."
            }]
        }]}
        self.assertEqual(validate_document(data), [])

    def test_duplicate_versions_are_rejected(self):
        data = {"firmware": [
            {"version": "23.5.0", "status": "NOT_VERIFIED"},
            {"version": "23.5.0", "status": "NOT_VERIFIED"}
        ]}
        self.assertTrue(any("duplicate firmware version" in e for e in validate_document(data)))

    def test_invalid_date_is_rejected_for_supported_record(self):
        data = {"firmware": [{
            "version": "test-only",
            "status": "SUPPORTED",
            "build_id": "test-build",
            "hardware": "test device",
            "test_date": "not-a-date",
            "test_method": "controlled validation",
            "reviewer": "test reviewer",
            "evidence": [{
                "title": "Synthetic test evidence",
                "source": "https://example.org/evidence",
                "summary": "Synthetic fixture."
            }]
        }]}
        self.assertTrue(any("test_date must use YYYY-MM-DD" in e for e in validate_document(data)))


if __name__ == "__main__":
    unittest.main()
