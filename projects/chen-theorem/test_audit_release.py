"""出版产物联检的合成正、负向单元测试；实际PDF另由构建脚本核验。"""
import unittest
from audit_release import check_logs, check_pdf


class ReleaseChecks(unittest.TestCase):
    def setUp(self):
        self.log = "Output written on main.xdv (3 pages, 123 bytes).\n"
        self.blg = "[0] Biber> INFO - Output to main.bbl\n"
        self.bbl = "\\entry{chen}{article}{}\n\\entry{wu}{article}{}\n"
        self.bib = "@article{chen,\n}\n@article{wu,\n}\n"
        self.info = "Pages: 3\nEncrypted: no\nJavaScript: no\n"
        self.sizes = "".join(f"Page {n} size: 595.28 x 841.89 pts (A4)\n" for n in range(1, 4))
        self.fonts = "name type encoding emb sub uni object ID\n---\nTestFont Type1 Builtin yes yes yes 1 0\n"

    def test_positive(self):
        self.assertEqual(check_logs(self.log, self.blg, self.bbl, self.bib), (3, 2))
        self.assertEqual(check_pdf(self.info, self.sizes, self.fonts, 3), 1)

    def test_log_rejections(self):
        cases = (
            ("空日志", "", self.blg, self.bbl),
            ("缺字", self.log+"Missing character: X\n", self.blg, self.bbl),
            ("紧急停止", self.log+"Emergency stop\n", self.blg, self.bbl),
            ("Biber错误", self.log, self.blg+"ERROR - error\n", self.bbl),
            ("缺少书目", self.log, self.blg, "\\entry{chen}{article}{}\n"),
            ("无Biber成功标记", self.log, "", self.bbl),
            ("重复书目", self.log, self.blg, self.bbl+"\\entry{wu}{article}{}\n"),
        )
        for name, log, blg, bbl in cases:
            with self.subTest(name=name), self.assertRaises(ValueError):
                check_logs(log, blg, bbl, self.bib)

    def test_pdf_rejections(self):
        cases = (
            ("页数不同", self.info, self.sizes, self.fonts, 4),
            ("非A4", self.info, self.sizes.replace("595.28", "612", 1), self.fonts, 3),
            ("加密", self.info.replace("Encrypted: no", "Encrypted: yes"), self.sizes, self.fonts, 3),
            ("JavaScript", self.info.replace("JavaScript: no", "JavaScript: yes"), self.sizes, self.fonts, 3),
            ("缺少页面尺寸", self.info, self.sizes.splitlines()[0], self.fonts, 3),
            ("未嵌入字体", self.info, self.sizes, self.fonts.replace("yes yes", "no yes", 1), 3),
            ("无字体", self.info, self.sizes, "", 3),
        )
        for name, info, sizes, fonts, pages in cases:
            with self.subTest(name=name), self.assertRaises(ValueError):
                check_pdf(info, sizes, fonts, pages)


if __name__ == "__main__":
    unittest.main()
