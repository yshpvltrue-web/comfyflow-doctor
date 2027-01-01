import unittest
from inventory import check_inventory

class InventoryTests(unittest.TestCase):
    def test_missing_node(self):
        self.assertEqual(check_inventory({"1":{"class_type":"Custom","inputs":{}}}, {}), ["1: unavailable node class Custom"])
    def test_missing_model(self):
        metadata = {"Loader":{"input":{"required":{"model":[["a.safetensors"]]}}}}
        workflow = {"1":{"class_type":"Loader","inputs":{"model":"b.safetensors"}}}
        self.assertEqual(check_inventory(workflow, metadata), ["1.model: unavailable option b.safetensors"])
        workflow["1"]["inputs"]["model"] = "a.safetensors"
        self.assertEqual(check_inventory(workflow, metadata), [])
    def test_required(self):
        metadata = {"Loader":{"input":{"required":{"model":["STRING"]}}}}
        self.assertEqual(check_inventory({"1":{"class_type":"Loader","inputs":{}}}, metadata), ["1.model: required input missing"])
