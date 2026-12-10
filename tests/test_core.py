import unittest

from textkit import slugify, truncate, word_count, wrap


class Slugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")


class Truncate(unittest.TestCase):
    def test_short_text_unchanged(self):
        self.assertEqual(truncate("abc", 5), "abc")


class WordCount(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(word_count("one two three"), 3)

    def test_repeated_spaces(self):
        self.assertEqual(word_count("a  b"), 2)
        self.assertEqual(word_count("hello   world"), 2)

    def test_leading_trailing_spaces(self):
        self.assertEqual(word_count(" a b "), 2)

    def test_empty(self):
        self.assertEqual(word_count(""), 0)
        self.assertEqual(word_count("   "), 0)


class Wrap(unittest.TestCase):
    def test_wraps(self):
        self.assertEqual(wrap("aa bb cc", 5), ["aa bb", "cc"])


if __name__ == "__main__":
    unittest.main()
