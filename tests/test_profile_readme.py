import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit
from xml.etree import ElementTree


ROOT = Path(__file__).resolve().parents[1]
README = ROOT / "README.md"


class ProfileReadmeTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.content = README.read_text(encoding="utf-8")

    def test_relative_markdown_images_exist(self):
        image_paths = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", self.content)
        self.assertTrue(image_paths)
        for image_path in image_paths:
            with self.subTest(path=image_path):
                self.assertTrue((ROOT / image_path).is_file())

    def test_banner_is_well_formed_svg(self):
        ElementTree.parse(ROOT / "assets" / "banner.svg")

    def test_github_links_use_the_public_account(self):
        links = re.findall(r"\]\((https://github\.com/[^)]+)\)", self.content)
        self.assertTrue(links)
        self.assertTrue(
            all(
                urlsplit(link).netloc == "github.com"
                and urlsplit(link).path.startswith("/houssainjacoum91-hue")
                for link in links
            )
        )

    def test_generic_linkedin_homepage_is_not_present(self):
        self.assertNotIn("https://www.linkedin.com/", self.content)


if __name__ == "__main__":
    unittest.main()
