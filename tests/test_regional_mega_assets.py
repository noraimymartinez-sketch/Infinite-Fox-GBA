import unittest
from tools.validate_regional_mega_assets import load, validate
class RegionalMegaAssetTests(unittest.TestCase):
    def test_complete_new_content_inventory(self):
        errors=validate(load("data/forms/forms.json"),load("data/systems/battle_mechanics.json"),load("data/abilities/abilities.json"),load("data/visuals/regional-mega-assets.json"))
        self.assertEqual(errors,[])
    def test_rejects_missing_sprite_record(self):
        forms=load("data/forms/forms.json");battle=load("data/systems/battle_mechanics.json");abilities=load("data/abilities/abilities.json");manifest=load("data/visuals/regional-mega-assets.json")
        manifest["assets"].pop()
        self.assertTrue(any("exactly 70" in e or "cover each new Mega" in e for e in validate(forms,battle,abilities,manifest)))
if __name__=="__main__": unittest.main()
