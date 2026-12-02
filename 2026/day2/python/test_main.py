import unittest

from main import next_furthest, part1


class Day2Tests(unittest.TestCase):
    def test_first_instruction_is_executed(self):
        for program, expected in [("r", 6), ("y", 2), ("rr", 12)]:
            with self.subTest(program=program):
                self.assertEqual(part1(program), expected)

    def test_next_furthest_uses_distance_not_remaining_count(self):
        self.assertEqual(next_furthest("r", {"o": 10, "r": 1}), "r")


if __name__ == "__main__":
    unittest.main()
