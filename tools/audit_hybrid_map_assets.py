#!/usr/bin/env python3
"""Read-only audit of Emerald/FRLG map assets for a future hybrid build.

This tool inspects an external pokeemerald-expansion checkout. It does not
modify upstream files or claim that the maps are integrated into the game.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Any


def _read_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def audit(root: Path) -> dict[str, Any]:
    maps_root = root / "data" / "maps"
    groups_path = maps_root / "map_groups.json"
    layouts_path = root / "data" / "layouts" / "layouts.json"
    groups_data = _read_json(groups_path)
    layouts_data = _read_json(layouts_path)

    group_order = groups_data.get("group_order", [])
    layout_by_id = {
        item.get("id"): item
        for item in layouts_data.get("layouts", [])
        if isinstance(item, dict) and item.get("id")
    }

    records: list[dict[str, Any]] = []
    missing_map_files: list[str] = []
    for group in group_order:
        names = groups_data.get(group, [])
        if not isinstance(names, list):
            continue
        for map_name in names:
            map_path = maps_root / map_name / "map.json"
            if not map_path.is_file():
                missing_map_files.append(f"{group}/{map_name}")
                continue
            data = _read_json(map_path)
            is_frlg_group = group.endswith("_Frlg")
            default_region = "REGION_KANTO" if is_frlg_group else "REGION_HOENN"
            region = data.get("region") or default_region
            layout_id = data.get("layout")
            layout = layout_by_id.get(layout_id)
            layout_version = (layout or {}).get("layout_version")
            if not layout_version:
                layout_version = "frlg" if is_frlg_group else "emerald"
            records.append({
                "group": group,
                "name": map_name,
                "id": data.get("id"),
                "region": region,
                "layout_id": layout_id,
                "layout_version": layout_version,
                "layout_found": layout is not None,
                "border_found": bool(layout and layout.get("border_filepath") and (root / layout["border_filepath"]).is_file()),
                "blockdata_found": bool(layout and layout.get("blockdata_filepath") and (root / layout["blockdata_filepath"]).is_file()),
                "connections": [x.get("map") for x in (data.get("connections") or []) if isinstance(x, dict) and x.get("map")],
                "warp_destinations": [x.get("dest_map") for x in (data.get("warp_events") or []) if isinstance(x, dict) and x.get("dest_map")],
            })

    known_ids = {item["id"] for item in records if item["id"]}
    missing_layouts = sorted({item["layout_id"] for item in records if not item["layout_found"] and item["layout_id"]})
    missing_layout_files = sorted({
        item["layout_id"] for item in records
        if item["layout_found"] and (not item["border_found"] or not item["blockdata_found"])
    })
    dangling_connections = []
    dangling_warps = []
    for item in records:
        for target in item["connections"]:
            if target not in known_ids:
                dangling_connections.append(f'{item["name"]} -> {target}')
        for target in item["warp_destinations"]:
            if target not in known_ids:
                dangling_warps.append(f'{item["name"]} -> {target}')

    by_region = Counter(item["region"] for item in records)
    kanto = [item for item in records if item["region"] == "REGION_KANTO"]
    kanto_groups = sorted({item["group"] for item in kanto})
    pallet = next((item for item in kanto if item["name"] == "PalletTown_Frlg"), None)

    return {
        "root": str(root),
        "total_maps": len(records),
        "maps_by_region": dict(sorted(by_region.items())),
        "kanto_map_count": len(kanto),
        "kanto_group_count": len(kanto_groups),
        "kanto_groups": kanto_groups,
        "pallet_town_poc": pallet,
        "missing_map_files": sorted(missing_map_files),
        "missing_layouts": missing_layouts,
        "missing_layout_files": missing_layout_files,
        "dangling_connections": sorted(dangling_connections),
        "dangling_warps": sorted(dangling_warps),
        "hybrid_ready": not any((
            missing_map_files, missing_layouts, missing_layout_files,
            dangling_connections, dangling_warps,
        )) and bool(pallet),
        "note": "Auditoría estática de archivos; no demuestra que mapjson, scripts, gráficos ni el motor acepten una compilación híbrida.",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Ruta al checkout externo de pokeemerald-expansion")
    parser.add_argument("--json", action="store_true", help="Imprimir el informe completo como JSON")
    args = parser.parse_args()
    report = audit(args.root.resolve())
    if args.json:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    else:
        print(f"Mapas inspeccionados: {report['total_maps']}")
        print(f"Mapas Kanto: {report['kanto_map_count']} en {report['kanto_group_count']} grupos")
        print(f"Mapas por región: {report['maps_by_region']}")
        print(f"Archivos de mapa ausentes: {len(report['missing_map_files'])}")
        print(f"Layouts ausentes: {len(report['missing_layouts'])}")
        print(f"Archivos de layout ausentes: {len(report['missing_layout_files'])}")
        print(f"Conexiones sin destino: {len(report['dangling_connections'])}")
        print(f"Warps sin destino: {len(report['dangling_warps'])}")
        print(f"Pueblo Paleta disponible como POC: {'sí' if report['pallet_town_poc'] else 'no'}")
        print("Listo para integración híbrida: no (requiere adaptación del generador y validación en juego).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
