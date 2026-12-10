import unittest

from textkit import slugify, truncate, word_count, wrap


class Slugify(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(slugify("Hello World"), "hello-world")


class Truncate(unittest.TestCase):
    def test_short_text_unchanged(self):
        self.assertEqual(truncate("abc", 5), "abc")

    def test_text_exactly_at_limit_unchanged(self):
        self.assertEqual(truncate("abcde", 5), "abcde")

    def test_cut_text_fits_limit_including_suffix(self):
        self.assertEqual(truncate("abcdefghij", 5), "ab...")

    def test_limit_shorter_than_suffix(self):
        self.assertEqual(truncate("abcdefghij", 2), "..")


class WordCount(unittest.TestCase):
    def test_simple(self):
        self.assertEqual(word_count("one two three"), 3)


class Wrap(unittest.TestCase):
    def test_wraps(self):
        self.assertEqual(wrap("aa bb cc", 5), ["aa bb", "cc"])


if __name__ == "__main__":
    unittest.main()
