import unittest
from editor import inspect_editor

class EditorTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(inspect_editor({"nodes":[{"id":1,"type":"A"},{"id":2,"type":"B"}],"links":[[1,1,0,2,0,"IMAGE"]]}), [])
    def test_missing(self):
        self.assertIn("Link 1: missing endpoint 2", inspect_editor({"nodes":[{"id":1,"type":"A"}],"links":[[1,1,0,2,0,"IMAGE"]]}))
    def test_duplicate(self):
        self.assertIn("Duplicate node ID 1", inspect_editor({"nodes":[{"id":1,"type":"A"},{"id":1,"type":"B"}],"links":[]}))
    def test_invalid(self):
        self.assertTrue(inspect_editor({"nodes":[]}))
