import unittest
from tools.validate_legendary_awakening_catalog import validate

class LegendaryAwakeningCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import json
        from pathlib import Path
        root=Path(__file__).resolve().parents[1]
        files={"forms":"data/forms/forms.json","species":"data/pokedex/species.json","abilities":"data/abilities/abilities.json","moves":"data/moves/moves.json","relics":"data/systems/legendary-relic-quests.json","visuals":"data/visuals/legendary-awakening-assets.json"}
        cls.data={k:json.loads((root/p).read_text(encoding="utf-8")) for k,p in files.items()}
    def test_catalogs_are_cross_linked(self):
        self.assertEqual(validate(self.data),[])
    def test_missing_signature_move_is_detected(self):
        import copy
        bad=copy.deepcopy(self.data)
        bad["moves"]["moves"]=[]
        self.assertTrue(any("missing signature move" in e for e in validate(bad)))

if __name__=="__main__": unittest.main()
