import json, tempfile, unittest
from pathlib import Path
from tools.build_form_integration_readiness import build_report, write_report

class ReadinessTests(unittest.TestCase):
    def test_report_detects_pending_upstream_lookup_and_writes_outputs(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d)
            data={
              "data/forms/forms.json":{"forms":[{"form_key":"r","form_kind":"regional","species_key":"pikachu"},{"form_key":"c","form_kind":"convergent","species_key":"custom","convergent_species_key":"custom"},{"form_key":"s","form_kind":"special","species_key":"custom"}]},
              "data/pokedex/species.json":{"species":[{"species_key":"custom"}]},
              "data/systems/battle_mechanics.json":{"mega_form_registry":[{"form_id":"mega_x","species_id":"PIKACHU","engine_status":"not_integrated"}]},
              "data/project/form-engine-bindings.json":{"forms":[{"form_key":"r"},{"form_key":"c"}]},
              "data/visuals/regional-mega-assets.json":{"assets":[{"asset_kind":"regional","form_key":"r"},{"asset_kind":"convergent","form_key":"c"},{"asset_kind":"mega","form_id":"mega_x"}]}}
            for rel,obj in data.items():
                path=root/rel; path.parent.mkdir(parents=True,exist_ok=True); path.write_text(json.dumps(obj),encoding="utf-8")
            report=build_report(root)
            self.assertEqual(report["counts"]["regional"],1)
            self.assertTrue(report["regional_base_species_resolution"][0]["upstream_base_species_lookup_required"])
            self.assertEqual(report["consistency"]["unresolved_convergent_species"],[])
            out=root/"out"; write_report(report,out)
            self.assertTrue((out/"form-integration-readiness.json").exists())
            self.assertTrue((out/"FORM-INTEGRATION-READINESS.md").exists())

if __name__=="__main__": unittest.main()
