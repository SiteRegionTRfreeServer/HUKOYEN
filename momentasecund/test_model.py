import unittest
from model import validate_trace

class MomentasecundTraceTests(unittest.TestCase):
    def test_completed_invalidation_before_translation_use(self):
        trace = {"schema_version": 1, "events": [
            {"id": "e1", "actor": "PE0", "op": "TLBI_BROADCAST", "scope": "ASID7"},
            {"id": "e2", "actor": "PE0", "op": "DSB_COMPLETE", "scope": "ASID7"},
            {"id": "e3", "actor": "PE1", "op": "TRANSLATION_USE", "scope": "ASID7"}]}
        self.assertEqual(validate_trace(trace), [])

    def test_translation_use_before_completion_is_rejected(self):
        trace = {"schema_version": 1, "events": [
            {"id": "e1", "actor": "PE0", "op": "TLBI_BROADCAST", "scope": "ASID7"},
            {"id": "e2", "actor": "PE1", "op": "TRANSLATION_USE", "scope": "ASID7"},
            {"id": "e3", "actor": "PE0", "op": "DSB_COMPLETE", "scope": "ASID7"}]}
        self.assertTrue(any("occurs before DSB_COMPLETE" in e for e in validate_trace(trace)))

    def test_missing_completion_is_rejected(self):
        trace = {"schema_version": 1, "events": [{"id": "e1", "actor": "PE0", "op": "TLBI_BROADCAST", "scope": "ASID7"}]}
        self.assertTrue(any("has no later DSB_COMPLETE" in e for e in validate_trace(trace)))

    def test_other_scope_does_not_clear_pending_invalidation(self):
        trace = {"schema_version": 1, "events": [
            {"id": "e1", "actor": "PE0", "op": "TLBI_BROADCAST", "scope": "ASID7"},
            {"id": "e2", "actor": "PE0", "op": "DSB_COMPLETE", "scope": "ASID8"},
            {"id": "e3", "actor": "PE1", "op": "TRANSLATION_USE", "scope": "ASID7"}]}
        self.assertTrue(any("occurs before DSB_COMPLETE" in e for e in validate_trace(trace)))

    def test_duplicate_ids_are_rejected(self):
        event = {"id": "same", "actor": "PE0", "op": "STORE", "scope": "mem"}
        self.assertTrue(any("duplicate event id" in e for e in validate_trace({"schema_version": 1, "events": [event, dict(event)]})))

    def test_unknown_operation_is_rejected(self):
        trace = {"schema_version": 1, "events": [{"id": "e1", "actor": "PE0", "op": "MAGIC", "scope": "ASID7"}]}
        self.assertTrue(any("unsupported op" in e for e in validate_trace(trace)))

    def test_wrong_schema_is_rejected(self):
        self.assertTrue(any("schema_version must be 1" in e for e in validate_trace({"schema_version": 2, "events": []})))

if __name__ == "__main__":
    unittest.main()
