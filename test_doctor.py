import unittest
from doctor import inspect

def node(**inputs):
    return {"class_type": "Example", "inputs": inputs}

class DoctorTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(inspect({"1": node(), "2": node(image=["1", 0])}), [])
    def test_missing(self):
        self.assertIn("1.image: missing source 9", inspect({"1": node(image=["9", 0])}))
    def test_cycle(self):
        self.assertIn("Dependency cycle detected", inspect({"1": node(x=["2", 0]), "2": node(x=["1", 0])}))
    def test_negative_slot(self):
        self.assertIn("2.x: negative output index", inspect({"1": node(), "2": node(x=["1", -1])}))
    def test_invalid(self):
        self.assertTrue(inspect([]))
        self.assertTrue(inspect({"1": None}))
    def test_ui_export(self):
        self.assertTrue(inspect({"nodes": []}))

if __name__ == "__main__":
    unittest.main()
