import hashlib
import tempfile
import unittest
from pathlib import Path
from fingerprint import fingerprint, compare

class FingerprintTests(unittest.TestCase):
    def test_content_identity(self):
        with tempfile.TemporaryDirectory() as directory:
            a = Path(directory) / "a"
            b = Path(directory) / "b"
            a.write_bytes(b"abc")
            b.write_bytes(b"abc")
            self.assertEqual(fingerprint(a)["sha256"], hashlib.sha256(b"abc").hexdigest())
            self.assertTrue(compare(fingerprint(a), fingerprint(b)))
            b.write_bytes(b"abd")
            self.assertFalse(compare(fingerprint(a), fingerprint(b)))
    def test_empty(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "empty"
            path.touch()
            self.assertEqual(fingerprint(path)["bytes"], 0)
