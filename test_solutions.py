import unittest
from expression_matching.main import Solution as Matcher
from container_with_most_water.main import Solution as Container


class SolutionTests(unittest.TestCase):
    def test_full_match(self):
        for text, pattern, expected in [
            ("", "", True), ("", "a*", True), ("a", "ab", False),
            ("x", ".", True), ("ab", "aa*", False), ("aaa", "a*", True),
            ("aab", "c*a*b", True), ("mississippi", "mis*is*p*.", False),
        ]:
            with self.subTest(text=text, pattern=pattern):
                self.assertEqual(Matcher().isMatch(text, pattern), expected)

    def test_invalid_height(self):
        with self.assertRaises(ValueError):
            Container().maxArea([0, -1])
