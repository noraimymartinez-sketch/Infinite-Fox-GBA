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


def decode_number(data, pos):
    value = 0
    shift = 1
    while True:
        byte = data[pos]
        pos += 1
        value += (byte & 0x7F) * shift
        if byte & 0x80:
            return value, pos
        shift <<= 7
        value += shift


def apply_simple_patch(source, patch):
    assert patch[:4] == b"BPS1"
    pos = 4
    source_size, pos = decode_number(patch, pos)
    target_size, pos = decode_number(patch, pos)
    metadata_size, pos = decode_number(patch, pos)
    pos += metadata_size
    target = bytearray()
    footer = len(patch) - 12
    while len(target) < target_size:
        action, pos = decode_number(patch, pos)
        length = (action >> 2) + 1
        mode = action & 3
        if mode == 0:
            start = len(target)
            target.extend(source[start:start + length])
        elif mode == 1:
            target.extend(patch[pos:pos + length])
            pos += length
        else:
            raise AssertionError("test decoder only expects SourceRead/TargetRead")
    assert source_size == len(source)
    assert pos == footer
    assert struct.unpack_from("<I", patch, footer)[0] == zlib.crc32(source)
    assert struct.unpack_from("<I", patch, footer + 4)[0] == zlib.crc32(target)
    assert struct.unpack_from("<I", patch, footer + 8)[0] == zlib.crc32(patch[:footer + 8])
    return bytes(target)


class BpsPatchTests(unittest.TestCase):
    def test_round_trip_mixed_changes(self):
        source = b"abcdefghij"
        target = b"abcXYZgh!jkl"
        patch = MODULE.create_patch(source, target)
        self.assertEqual(apply_simple_patch(source, patch), target)

    def test_identical_files_use_source_read(self):
        source = b"same bytes"
        patch = MODULE.create_patch(source, source)
        self.assertEqual(apply_simple_patch(source, patch), source)
        self.assertLess(len(patch), len(source) + 32)

    def test_empty_target_is_supported_by_encoder(self):
        patch = MODULE.create_patch(b"source", b"")
        self.assertEqual(apply_simple_patch(b"source", patch), b"")

    def test_number_encoding_round_trips(self):
        for value in (0, 1, 127, 128, 255, 16384, 0xFFFFFFFF):
            encoded = MODULE.encode_number(value)
            decoded, end = decode_number(encoded, 0)
            self.assertEqual(decoded, value)
            self.assertEqual(end, len(encoded))

    def test_negative_number_is_rejected(self):
        with self.assertRaises(ValueError):
            MODULE.encode_number(-1)


if __name__ == "__main__":
    unittest.main()
