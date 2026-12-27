import copy
import json
import unittest

from tools.simulate_kanto_locality import (
    EventBlocked,
    complete_event,
    load_json,
    run_full_sequence,
    PLAN_PATH,
    STATE_EXAMPLE_PATH,
)


class KantoEventStateSimulationTests(unittest.TestCase):
    def setUp(self):
        self.plan = load_json(PLAN_PATH)
        self.state = load_json(STATE_EXAMPLE_PATH)

    def test_cannot_skip_to_starter_selection(self):
        with self.assertRaises(EventBlocked):
            complete_event(self.state, self.plan["events"][2])

    def test_full_sequence_persists_in_order(self):
        final = run_full_sequence(self.plan, self.state)
        self.assertEqual(
            final["regions"]["kanto"]["completed_events"],
            [event["id"] for event in self.plan["events"]],
        )
        self.assertTrue(final["regions"]["kanto"]["flags"]["route1_access"])

    def test_kanto_does_not_mutate_other_regions(self):
        before = copy.deepcopy(self.state)
        final = run_full_sequence(self.plan, self.state)
        self.assertEqual(final["regions"]["johto"], before["regions"]["johto"])
        self.assertEqual(final["regions"]["hoenn"], before["regions"]["hoenn"])

    def test_json_round_trip_preserves_state(self):
        final = run_full_sequence(self.plan, self.state)
        self.assertEqual(json.loads(json.dumps(final)), final)

    def test_original_state_is_not_mutated(self):
        before = copy.deepcopy(self.state)
        run_full_sequence(self.plan, self.state)
        self.assertEqual(self.state, before)

    def test_event_cannot_be_completed_twice(self):
        first = complete_event(self.state, self.plan["events"][0])
        with self.assertRaises(EventBlocked):
            complete_event(first, self.plan["events"][0])


if __name__ == "__main__":
    unittest.main()
