import unittest
from passport import build_passport, compare_passport

class PassportTests(unittest.TestCase):
    def test_minimal_manifest(self):
        workflow = {"1":{"class_type":"Loader","inputs":{"ckpt_name":"a.safetensors","text":"private prompt","image":"private.png"}}}
        metadata = {"Loader":{"input":{"required":{"ckpt_name":[["a.safetensors"]]}}}}
        manifest = build_passport(workflow, metadata)
        self.assertEqual(manifest, {"version":1,"classes":["Loader"],"models":[["Loader","ckpt_name","a.safetensors"]]})
        self.assertEqual(compare_passport(manifest, metadata), [])
        self.assertTrue(compare_passport(manifest, {}))
        self.assertTrue(compare_passport(manifest, {"Loader":{"input":{"required":{"ckpt_name":[["b.safetensors"]]}}}}))
    def test_unknown_version(self):
        with self.assertRaises(ValueError):
            compare_passport({"version":99}, {})

    def test_same_name_different_commit(self):
        workflow = {"1": {"class_type": "CustomNode", "inputs": {}}}
        metadata = {"CustomNode": {}}
        expected, older = "a" * 40, "b" * 40
        manifest = build_passport(workflow, metadata, {"CustomNode": expected})
        self.assertEqual(compare_passport(manifest, {}, {}), ["Unavailable node: CustomNode"])
        self.assertEqual(compare_passport(manifest, metadata, {}), ["Revision unverified: CustomNode"])
        self.assertEqual(compare_passport(manifest, metadata, {"CustomNode": expected}), [])
        self.assertEqual(compare_passport(manifest, metadata, {"CustomNode": older}),
                         [f"Commit mismatch: CustomNode (expected {expected}, found {older})"])

    def test_invalid_revision(self):
        with self.assertRaises(ValueError):
            build_passport({"1": {"class_type": "X"}}, {}, {"X": "abc"})
