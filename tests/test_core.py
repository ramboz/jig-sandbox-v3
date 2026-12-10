import unittest

from textkit import slugify, truncate, word_count, wrap


class Slugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")

    def test_collapses_separator_runs(self):
        self.assertEqual(slugify("hello   world"), "hello-world")
        self.assertEqual(slugify("Hello, World!"), "hello-world")

    def test_trims_leading_and_trailing_separators(self):
        self.assertEqual(slugify("  --Hello, World!!  "), "hello-world")


class Truncate(unittest.TestCase):
    def test_short_text_unchanged(self):
        self.assertEqual(truncate("abc", 5), "abc")


class WordCount(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(word_count("one two three"), 3)


class Wrap(unittest.TestCase):
    def test_wraps(self):
        self.assertEqual(wrap("aa bb cc", 5), ["aa bb", "cc"])


if __name__ == "__main__":
    unittest.main()
