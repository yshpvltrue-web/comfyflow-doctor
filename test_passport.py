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
