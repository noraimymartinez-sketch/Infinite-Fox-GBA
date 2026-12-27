import struct
import tempfile
import unittest
from pathlib import Path
from tools.validate_gba_visual_assets import png_info, validate_asset

def fake_png(width, height, depth=4, color_type=3, colors=16):
    signature = b"\x89PNG\r\n\x1a\n"
    ihdr = struct.pack(">IIBBBBB", width, height, depth, color_type, 0, 0, 0)
    def chunk(kind, data):
        import zlib
        return struct.pack(">I", len(data)) + kind + data + struct.pack(">I", zlib.crc32(kind + data) & 0xffffffff)
    return signature + chunk(b"IHDR", ihdr) + chunk(b"PLTE", bytes(colors * 3)) + chunk(b"IEND", b"")

class GbaVisualAssetTests(unittest.TestCase):
    def test_reads_indexed_sprite_profile(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sprite.png"
            p.write_bytes(fake_png(64, 64))
            info = png_info(p)
            self.assertEqual((info["width"], info["height"], info["palette_colors"]), (64, 64, 16))
            self.assertEqual(validate_asset(p, {"width":64,"height":64,"bit_depth":[4,8],"palette_colors":16}), [])

    def test_rejects_rgb_and_wrong_sprite_size(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sprite.png"
            p.write_bytes(fake_png(80, 64, depth=8, color_type=2, colors=24))
            errors = validate_asset(p, {"width":64,"height":64,"bit_depth":[4,8],"palette_colors":16})
            self.assertTrue(any("indexed color" in x for x in errors))
            self.assertTrue(any("width must be 64" in x for x in errors))

    def test_rejects_palette_overflow(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp) / "sprite.png"
            p.write_bytes(fake_png(64, 64, colors=20))
            errors = validate_asset(p, {"width":64,"height":64,"bit_depth":[4,8],"palette_colors":16})
            self.assertTrue(any("exceeds 16" in x for x in errors))

if __name__ == "__main__":
    unittest.main()
