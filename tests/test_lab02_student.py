"""Student-written tests for Lab 02 state behaviour."""

import unittest

from star_sprout_lab import InputState, initial_state, step


class StudentLab02Tests(unittest.TestCase):
    def test_pure_step_preserves_original_state(self) -> None:
        before = initial_state(seed=21)
        original_snapshot = before.snapshot()

        after = step(
            before,
            InputState(right=True, precision=True),
            0.04,
        )

        self.assertIsNot(after, before)
        self.assertEqual(before.snapshot(), original_snapshot)
        self.assertNotEqual(after.snapshot(), original_snapshot)

    def test_fixed_replay_produces_equal_snapshots(self) -> None:
        controls_sequence = [
            InputState(right=True),
            InputState(right=True, up=True),
            InputState(left=True, precision=True),
            InputState(down=True),
            InputState(left=True, right=True),
        ]
        dt_sequence = [0.02, 0.05, 0.04, 0.20, 0.01]

        first = initial_state(seed=73)
        second = initial_state(seed=73)

        for controls, dt in zip(controls_sequence, dt_sequence):
            first = step(first, controls, dt)
            second = step(second, controls, dt)

        self.assertEqual(first.snapshot(), second.snapshot())


if __name__ == "__main__":
    unittest.main()