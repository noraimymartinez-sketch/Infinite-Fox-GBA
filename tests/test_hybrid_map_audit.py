import json
import tempfile
import unittest
from pathlib import Path

from tools.audit_hybrid_map_assets import audit


class HybridMapAuditTests(unittest.TestCase):
    def test_audits_regions_layouts_and_links(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            maps = root / "data" / "maps"
            layouts = root / "data" / "layouts"
            layouts.mkdir(parents=True)
            (maps / "PalletTown_Frlg").mkdir(parents=True)
            (maps / "Route1").mkdir(parents=True)
            (layouts / "Pallet").mkdir()
            (layouts / "KantoRoute").mkdir()

            (maps / "map_groups.json").write_text(json.dumps({
                "group_order": ["gMapGroup_TownsAndRoutes", "gMapGroup_TownsAndRoutes_Frlg"],
                "gMapGroup_TownsAndRoutes": ["Route1"],
                "gMapGroup_TownsAndRoutes_Frlg": ["PalletTown_Frlg"],
            }), encoding="utf-8")
            (layouts / "layouts.json").write_text(json.dumps({
                "layouts": [
                    {"id": "LAYOUT_PALLET", "layout_version": "frlg",
                     "border_filepath": "data/layouts/Pallet/border.bin",
                     "blockdata_filepath": "data/layouts/Pallet/map.bin"},
                    {"id": "LAYOUT_ROUTE1", "layout_version": "emerald",
                     "border_filepath": "data/layouts/KantoRoute/border.bin",
                     "blockdata_filepath": "data/layouts/KantoRoute/map.bin"},
                ]
            }), encoding="utf-8")
            for folder in ["Pallet", "KantoRoute"]:
                (layouts / folder / "border.bin").write_bytes(b"b")
                (layouts / folder / "map.bin").write_bytes(b"m")

            (maps / "PalletTown_Frlg" / "map.json").write_text(json.dumps({
                "id": "MAP_PALLET_TOWN", "name": "PalletTown_Frlg",
                "layout": "LAYOUT_PALLET", "connections": [{"map": "MAP_ROUTE1"}],
                "warp_events": []
            }), encoding="utf-8")
            (maps / "Route1" / "map.json").write_text(json.dumps({
                "id": "MAP_ROUTE1", "name": "Route1", "region": "REGION_HOENN",
                "layout": "LAYOUT_ROUTE1", "connections": [],
                "warp_events": [{"dest_map": "MAP_PALLET_TOWN"}]
            }), encoding="utf-8")

            report = audit(root)
            self.assertEqual(report["kanto_map_count"], 1)
            self.assertEqual(report["kanto_group_count"], 1)
            self.assertIsNotNone(report["pallet_town_poc"])
            self.assertEqual(report["missing_layouts"], [])
            self.assertEqual(report["missing_layout_files"], [])
            self.assertEqual(report["dangling_connections"], [])
            self.assertEqual(report["dangling_warps"], [])

    def test_reports_missing_layout_and_destination(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp)
            maps = root / "data" / "maps"
            maps.mkdir(parents=True)
            (root / "data" / "layouts").mkdir()
            (maps / "map_groups.json").write_text(json.dumps({
                "group_order": ["gMapGroup_TownsAndRoutes_Frlg"],
                "gMapGroup_TownsAndRoutes_Frlg": ["PalletTown_Frlg"],
            }), encoding="utf-8")
            (root / "data" / "layouts" / "layouts.json").write_text(
                json.dumps({"layouts": []}), encoding="utf-8")
            (maps / "PalletTown_Frlg").mkdir()
            (maps / "PalletTown_Frlg" / "map.json").write_text(json.dumps({
                "id": "MAP_PALLET_TOWN", "layout": "LAYOUT_MISSING",
                "connections": [{"map": "MAP_NOWHERE"}], "warp_events": []
            }), encoding="utf-8")

            report = audit(root)
            self.assertEqual(report["missing_layouts"], ["LAYOUT_MISSING"])
            self.assertEqual(report["dangling_connections"], ["PalletTown_Frlg -> MAP_NOWHERE"])
            self.assertFalse(report["hybrid_ready"])


if __name__ == "__main__":
    unittest.main()
