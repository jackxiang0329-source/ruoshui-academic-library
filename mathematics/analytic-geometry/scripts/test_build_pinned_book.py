import subprocess
import tempfile
import unittest
from pathlib import Path
from build_pinned_book import build


class BuildTests(unittest.TestCase):
    def test_real_xelatex_and_guards(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            vendor = root / 'vendor/elegantbook/4.7'
            vendor.mkdir(parents=True)
            cls = vendor / 'elegantbook.cls'
            cls.write_text('\\NeedsTeXFormat{LaTeX2e}\n\\ProvidesClass{elegantbook}[2026/01/01 fixture]\n\\LoadClass{article}\n')
            sha = subprocess.check_output(['git','hash-object',str(cls)],text=True).strip()
            book = root / 'books/sample'
            book.mkdir(parents=True)
            (book/'main.tex').write_text('\\documentclass{elegantbook}\n\\begin{document}Test $x^2$.\\end{document}\n')
            with self.assertRaises(ValueError):
                build(root, '../sample', sha)
            with self.assertRaises(ValueError):
                build(root, 'sample', '0'*40)
            build(root, 'sample', sha)
            self.assertTrue((book/'main.pdf').stat().st_size > 0)
            (book/'elegantbook.cls').write_text(cls.read_text())
            with self.assertRaisesRegex(ValueError, 'Wrong class selected'):
                build(root, 'sample', sha)


if __name__ == '__main__':
    unittest.main()
