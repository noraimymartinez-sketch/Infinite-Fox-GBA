import importlib.util
import struct
import unittest
import zlib
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "tools" / "create_bps_patch.py"
SPEC = importlib.util.spec_from_file_location("create_bps_patch", MODULE_PATH)
MODULE = importlib.util.module_from_spec(SPEC)
assert SPEC.loader is not None
SPEC.loader.exec_module(MODULE)


class BpsPatchTests(unittest.TestCase):
    def test_round_trip_mixed_changes(self):
        source = b"abcdefghij"
        target = b"abcXYZgh!jkl"
        patch = MODULE.create_patch(source, target)
        self.assertEqual(MODULE.apply_generated_patch(source, patch), target)

    def test_identical_files_use_source_read(self):
        source = b"same bytes"
        patch = MODULE.create_patch(source, source)
        self.assertEqual(MODULE.apply_generated_patch(source, patch), source)
        self.assertLess(len(patch), len(source) + 32)

    def test_empty_target_is_supported_by_encoder(self):
        patch = MODULE.create_patch(b"source", b"")
        self.assertEqual(MODULE.apply_generated_patch(b"source", patch), b"")

    def test_number_encoding_round_trips(self):
        for value in (0, 1, 127, 128, 255, 16384, 0xFFFFFFFF):
            encoded = MODULE.encode_number(value)
            decoded, end = MODULE.decode_number(encoded, 0, len(encoded))
            self.assertEqual(decoded, value)
            self.assertEqual(end, len(encoded))

    def test_negative_number_is_rejected(self):
        with self.assertRaises(ValueError):
            MODULE.encode_number(-1)

    def test_rejects_wrong_source_size(self):
        patch = MODULE.create_patch(b"source", b"target")
        with self.assertRaisesRegex(ValueError, "source size"):
            MODULE.apply_generated_patch(b"wrong", patch)

    def test_rejects_corrupt_patch_crc(self):
        patch = bytearray(MODULE.create_patch(b"source", b"target"))
        patch[-1] ^= 0x01
        with self.assertRaisesRegex(ValueError, "patch CRC32"):
            MODULE.apply_generated_patch(b"source", bytes(patch))

    def test_rejects_corrupt_target_crc(self):
        patch = bytearray(MODULE.create_patch(b"source", b"target"))
        patch[-8] ^= 0x01
        with self.assertRaisesRegex(ValueError, "target CRC32"):
            MODULE.apply_generated_patch(b"source", bytes(patch))

    def test_rejects_truncated_patch(self):
        with self.assertRaises(ValueError):
            MODULE.apply_generated_patch(b"source", b"BPS1")

    def test_metadata_round_trip(self):
        source, target = b"abcdef", b"abXYef"
        patch = MODULE.create_patch(source, target, metadata=b"test metadata")
        self.assertEqual(MODULE.apply_generated_patch(source, patch), target)


if __name__ == "__main__":
    unittest.main()
