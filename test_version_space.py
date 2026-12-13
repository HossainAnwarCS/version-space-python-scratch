import unittest

from version_space import (
    REFERENCE,
    TRAINING_DATA,
    generate_hypotheses,
    encode_example,
    covers,
    update_version_space,
)


class VersionSpaceTests(unittest.TestCase):
    def test_generate(self):
        self.assertEqual(
            generate_hypotheses(3),
            {"000", "001", "010", "011", "100", "101", "110", "111"},
        )
        self.assertEqual(generate_hypotheses(2), {"00", "01", "10", "11"})

    def test_encode(self):
        self.assertEqual(encode_example(REFERENCE, ("square", "blue", "large")), "001")
        self.assertEqual(encode_example(REFERENCE, ("circle", "yellow", "middle")), "000")
        self.assertEqual(encode_example(REFERENCE, REFERENCE), "111")

    def test_covers(self):
        self.assertTrue(covers("001", "011"))
        self.assertTrue(covers("000", "000"))
        self.assertTrue(covers("110", "111"))
        self.assertFalse(covers("110", "001"))
        self.assertFalse(covers("001", "110"))

    def test_update(self):
        candidates = {"001", "000"}
        self.assertEqual(update_version_space(candidates, "000", False), {"001"})
        self.assertEqual(update_version_space({"001"}, "110", False), {"001"})
        self.assertEqual(update_version_space({"001"}, "000", True), set())

    def test_complete_learning(self):
        candidates = generate_hypotheses(len(REFERENCE))
        sizes = []
        for example, label in TRAINING_DATA:
            candidates = update_version_space(
                candidates, encode_example(REFERENCE, example), label
            )
            sizes.append(len(candidates))
        self.assertEqual(sizes, [8, 2, 1, 1, 1])
        self.assertEqual(candidates, {"001"})


if __name__ == "__main__":
    unittest.main()
