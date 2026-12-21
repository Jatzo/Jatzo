"""Checks that the README and its images keep every fact the old plain README stated, and break no house rule.

Run: python -m unittest test_build_readme_assets (from this folder).
"""

import re
import unittest
from pathlib import Path
from xml.etree import ElementTree

import build_readme_assets as build

REPOSITORY = Path(__file__).resolve().parents[3]
README = REPOSITORY / "README.md"
SVG = "{http://www.w3.org/2000/svg}"

# Every figure and every stated limit from the previous README. Each must still be on the profile,
# in the README text or in an image's visible text. Numbers written as words are listed as words.
FACTS_THAT_MUST_SURVIVE = [
    "2,331", "four targets", "19 of 400", "1,404", "400 ticks", "Five civilisations", "391 of 403",
    "23 test documents", "86%", "95%", "173 tests", "352 tests", "2,014 tests", "172 detection rules",
    "5 free checks a month", "first laptop at 9", "end of 2025",
    "says when it does not know", "none reached the attacker", "not yet accurate enough",
    "code stays private", "synthetic by default", "not affiliated with Jagex", "ranked the right passages worse",
    "joe@jatzo.co.uk", "North East England or remote",
]


def visible_text(markup: str) -> str:
    root = ElementTree.fromstring(markup)
    return " ".join("".join(element.itertext()) for element in root.iter(f"{SVG}text"))


def alt_by_image(readme: str) -> dict[str, str]:
    return dict(re.findall(r'<img src="assets/readme/([\w-]+)-light\.svg"[^>]*alt="([^"]+)"', readme))


class BuiltImages(unittest.TestCase):
    def setUp(self):
        self.files = build.every_file()

    def test_builder_makes_exactly_the_files_the_readme_points_at(self):
        wanted = sorted(set(re.findall(r"assets/readme/([\w-]+\.svg)", README.read_text(encoding="utf-8"))))
        self.assertEqual(sorted(self.files), wanted)

    def test_every_image_is_well_formed_svg_under_100_kb(self):
        for name, markup in self.files.items():
            with self.subTest(name):
                self.assertTrue(ElementTree.fromstring(markup).tag.endswith("svg"))
                self.assertLess(len(markup.encode("utf-8")), 100_000)

    def test_every_card_shows_its_name_reading_and_limit(self):
        for project in build.PROJECTS:
            shown = visible_text(build.card_svg(project))
            with self.subTest(project["slug"]):
                self.assertIn(project["name"], shown)
                self.assertIn(project["reading"], shown)
                self.assertIn(project["limit"], shown)

    def test_a_question_too_long_for_two_lines_is_refused(self):
        project = dict(build.PROJECTS[0], question="word " * 40)
        with self.assertRaises(ValueError):
            build.card_svg(project)

    def test_the_hero_shows_the_headline_and_both_trail_values(self):
        shown = " ".join(visible_text(build.hero_svg()).split())
        self.assertIn(" ".join(build.HERO_HEADLINE), shown)
        for _, value, _ in build.HERO_TRAIL:
            self.assertIn(value, shown)

    def test_the_hero_does_not_repeat_the_link_tiles(self):
        shown = visible_text(build.hero_svg())
        for link in build.LINKS:
            with self.subTest(link["slug"]):
                self.assertNotIn(link["value"], shown)

    def test_every_link_tile_shows_its_label_and_address(self):
        for link in build.LINKS + build.LOWER_LINKS:
            shown = visible_text(build.link_svg(link))
            with self.subTest(link["slug"]):
                self.assertIn(link["label"], shown)
                self.assertIn(link["value"], shown)

    def test_every_text_line_fits_its_image(self):
        # Segoe UI averages about 0.5 of its font size a character, so a line's width can be estimated.
        for name, markup in self.files.items():
            root = ElementTree.fromstring(markup)
            width = float(root.get("viewBox").split()[2])
            for element in root.iter(f"{SVG}text"):
                content = "".join(element.itertext())
                right = float(element.get("x")) + len(content) * float(element.get("font-size")) * 0.5
                with self.subTest(name, text=content[:30]):
                    self.assertLessEqual(right, width)

    def test_no_image_breaks_a_writing_rule(self):
        for name, markup in self.files.items():
            with self.subTest(name):
                self.assertNotIn("\u2014", markup)
                self.assertNotIn("!", visible_text(markup))
                self.assertEqual(re.findall(r".{0,30}[,;] and\b", markup, re.IGNORECASE), [])

    def test_every_animated_image_stops_for_reduced_motion(self):
        for name, markup in self.files.items():
            if "@keyframes" in markup:
                with self.subTest(name):
                    self.assertIn("prefers-reduced-motion", markup)

    def test_no_image_loads_anything_from_outside(self):
        # GitHub shows these through <img>, which blocks scripts and remote resources anyway.
        for name, markup in self.files.items():
            with self.subTest(name):
                self.assertNotIn("<script", markup)
                self.assertNotIn("href=", markup)
                self.assertNotIn("@import", markup)
                self.assertNotIn("url(http", markup)

    def test_every_committed_image_matches_what_the_builder_writes(self):
        # A changed figure with no rebuild would leave the README showing the old image.
        for name, markup in self.files.items():
            with self.subTest(name):
                committed = build.OUTPUT_FOLDER / name
                self.assertEqual(committed.read_text(encoding="utf-8"), markup, "run build_readme_assets.py")


class ReadmeText(unittest.TestCase):
    def setUp(self):
        self.readme = README.read_text(encoding="utf-8")

    def test_every_fact_from_the_old_readme_is_still_on_the_profile(self):
        everything_shown = self.readme + " ".join(visible_text(markup) for markup in build.every_file().values())
        flattened = re.sub(r"\s+", " ", everything_shown)
        for fact in FACTS_THAT_MUST_SURVIVE:
            with self.subTest(fact):
                self.assertTrue(fact in flattened, f"{fact!r} is no longer on the profile")

    def test_every_alt_text_carries_the_figures_its_image_shows(self):
        # Alt text is typed by hand in the README, so a figure changed in the builder must change there too.
        alts = alt_by_image(self.readme)
        for project in build.PROJECTS:
            with self.subTest(project["slug"]):
                self.assertIn(project["reading"], alts[f'card-{project["slug"]}'])
        for _, value, _ in build.HERO_TRAIL:
            with self.subTest(value):
                self.assertIn(value.lower(), alts["hero"].lower())

    def test_every_panel_alt_text_carries_its_words(self):
        alts = alt_by_image(self.readme)
        for name, panel in build.PANELS.items():
            for _, words in panel["paragraphs"]:
                with self.subTest(name, words=words[:30]):
                    self.assertIn(words, alts[name])

    def test_research_points_at_the_write_ups_repo(self):
        # The research and write-ups live in their own repo, so the profile links there instead of listing them.
        self.assertEqual(build.PANEL_LINKS["panel-research"], "https://github.com/Jatzo/Joes-Personal-Write-Ups")
        self.assertNotIn("jatzo.co.uk/research", self.readme)

    def test_every_linked_image_opens_its_address(self):
        # A picture on GitHub carries one link, so each tile and panel is wrapped in exactly one.
        hrefs = {f'link-{link["slug"]}': link["href"] for link in build.LINKS} | build.PANEL_LINKS
        for name, href in hrefs.items():
            with self.subTest(name):
                pattern = rf'<a href="([^"]+)"><picture>[^\n]*assets/readme/{name}-light\.svg'
                self.assertEqual(re.findall(pattern, self.readme), [href])

    def test_readme_keeps_both_dropdowns_and_the_skill_icons(self):
        self.assertEqual(self.readme.count("<details>"), 2)
        self.assertIn("skillicons.dev/icons?i=py%2Cts", self.readme)

    def test_the_skill_icons_are_centred(self):
        self.assertRegex(self.readme, r'<p align="center">\s*<picture>\s*<source[^>]*skillicons\.dev')

    def test_every_image_the_readme_points_at_exists(self):
        for path in re.findall(r'(?:src|srcset)="(assets/[^"]+)"', self.readme):
            with self.subTest(path):
                self.assertTrue((REPOSITORY / path).is_file())

    def test_readme_points_at_no_leftover_image(self):
        # Files from older looks may still sit in the folder until they are deleted by hand.
        for leftover in ("card-pitwall", "header.svg"):
            with self.subTest(leftover):
                self.assertNotIn(leftover, self.readme)

    def test_no_srcset_url_holds_a_raw_comma(self):
        # GitHub splits srcset on commas, so a raw comma cuts the URL short. Commas must be %2C there.
        for url in re.findall(r'srcset="([^"]+)"', self.readme):
            with self.subTest(url):
                self.assertNotIn(",", url)

    def test_readme_has_no_em_dash_exclamation_mark_or_comma_before_and(self):
        # Alt text holds much of the copy, so the raw file is checked, tags and all.
        self.assertNotIn("\u2014", self.readme)
        self.assertNotIn("!", self.readme.replace("![", ""))
        self.assertEqual(re.findall(r".{0,30}[,;] and\b", self.readme, re.IGNORECASE), [])


if __name__ == "__main__":
    unittest.main()
