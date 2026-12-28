import unittest
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "tools"))
from validate_kanto_beta_content import validate

class KantoBetaContentTests(unittest.TestCase):
    def test_first_kanto_beta_contract_is_complete(self):
        self.assertEqual(validate(), [])

    def test_extended_trainer_flags_preserve_emerald_system_flag_offsets(self):
        patch = (Path(__file__).resolve().parents[1] / "patches/beta/0010-extended-trainer-defeat-flags.patch").read_text(encoding="utf-8")
        self.assertIn("TRAINER_FLAGS_START + TRAINER_FLAGS_LEGACY_COUNT - 1", patch)
        self.assertIn("MAX_TRAINERS_COUNT_EMERALD (TRAINER_FLAGS_LEGACY_COUNT + TRAINER_FLAGS_EXTENDED_COUNT)", patch)
        added_lines = "\n".join(line[1:] for line in patch.splitlines() if line.startswith("+") and not line.startswith("+++"))
        self.assertNotIn("TRAINER_FLAGS_START + MAX_TRAINERS_COUNT - 1", added_lines)
        self.assertIn("#define TRAINERS_COUNT_EMERALD     2048", added_lines)
        self.assertIn("#define MAX_TRAINERS_COUNT_EMERALD (TRAINER_FLAGS_LEGACY_COUNT + TRAINER_FLAGS_EXTENDED_COUNT)", added_lines)

if __name__ == "__main__":
    unittest.main()
