#!/usr/bin/env python3
"""Pruebas unitarias para las funciones puras de tools/index.py."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import index  # noqa: E402


class TestIndexPureFunctions(unittest.TestCase):
    def test_split_front_matter(self):
        fm, body = index.split_front_matter("---\ntitle: Hola\ndraft: false\n---\nCuerpo")
        self.assertEqual(fm, "title: Hola\ndraft: false")
        self.assertEqual(body, "Cuerpo")

    def test_parse_meta_tags_and_booleans(self):
        meta = index.parse_meta("title: 'SQL en Hugo'\ntags: [sql, sqlite]\ndraft: true")
        self.assertEqual(meta["title"], "SQL en Hugo")
        self.assertEqual(meta["tags"], ["sql", "sqlite"])
        self.assertIs(meta["draft"], True)

    def test_plain_strips_markdown(self):
        md = "# Titulo\n\nTexto con **negrita**, `codigo` y [enlace](https://ejemplo.com)."
        self.assertEqual(index.plain(md), "Titulo Texto con negrita, codigo y enlace.")

    def test_word_count(self):
        self.assertEqual(index.word_count("uno dos tres cuatro"), 4)
        self.assertEqual(index.word_count(""), 0)

    def test_url_of(self):
        self.assertEqual(index.url_of(Path("content/posts/hola.md")), "/posts/hola/")
        self.assertEqual(index.url_of(Path("content/about.md")), "/about/")

    def test_parse_args_drafts(self):
        self.assertFalse(index.parse_args([]).drafts)
        self.assertTrue(index.parse_args(["--drafts"]).drafts)
        self.assertTrue(index.parse_args(["-D"]).drafts)


if __name__ == "__main__":
    unittest.main()
