from __future__ import annotations

import unittest

from ini_parser import INIParseError, parse, parse_file, render

class TestINIParser(unittest.TestCase):
    def test_sections_and_values(self) -> None:
        document = parse(
            "# global settings\n"
            "name = demo\n"
            "\n"
            "[server]\n"
            "host = localhost   ; inline comment\n"
            "port = 8080\n"
        )
        self.assertEqual(document["DEFAULT"]["name"], "demo")
        self.assertEqual(document["server"]["host"], "localhost")
        self.assertEqual(document["server"]["port"], "8080")

    def test_quoted_values_and_roundtrip(self) -> None:
        text = '[app]\ntitle = "hello world"\nnote = "say \\"hi\\""\n'
        document = parse(text)
        self.assertEqual(document["app"]["title"], "hello world")
        self.assertEqual(document["app"]["note"], 'say "hi"')
        self.assertEqual(parse(render(document)), document)

    def test_errors_and_duplicates(self) -> None:
        with self.assertRaises(INIParseError):
            parse("key_without_separator")
        with self.assertRaises(INIParseError):
            parse("[]\nkey = value")
        self.assertEqual(parse("a = 1\na = 2")["DEFAULT"]["a"], "2")

if __name__ == '__main__':
    unittest.main()
