import unittest

import textkit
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


class Wrap(unittest.TestCase):
    def test_wraps(self):
        self.assertEqual(wrap("aa bb cc", 5), ["aa bb", "cc"])


class CamelToSnake(unittest.TestCase):
    def convert(self, name):
        return textkit.camel_to_snake(name)

    def test_exported(self):
        self.assertIn("camel_to_snake", textkit.__all__)

    def test_camel_and_pascal(self):
        self.assertEqual(self.convert("camelCase"), "camel_case")
        self.assertEqual(self.convert("PascalCase"), "pascal_case")

    def test_acronym_is_one_word(self):
        self.assertEqual(self.convert("HTTPServerError"), "http_server_error")
        self.assertEqual(self.convert("getHTTPResponse"), "get_http_response")

    def test_trailing_acronym(self):
        self.assertEqual(self.convert("userID"), "user_id")

    def test_unchanged(self):
        self.assertEqual(self.convert("simple"), "simple")
        self.assertEqual(self.convert("already_snake"), "already_snake")

    def test_empty(self):
        self.assertEqual(self.convert(""), "")


if __name__ == "__main__":
    unittest.main()
