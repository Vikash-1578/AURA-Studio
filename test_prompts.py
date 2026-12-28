import copy
from pathlib import Path
import re
import unittest

import papercraft as pc
import prompts
from test_papercraft import browser

HERE = Path(__file__).resolve().parent


class PromptTests(unittest.TestCase):
    def test_every_finished_style_has_a_card(self):
        every = prompts.cards()
        self.assertEqual(sum(len(s) for s in every.values()), 327)
        for look, styles in every.items():
            self.assertEqual(set(styles), set(pc.look({"look": look})["styles"]), look)
            self.assertEqual(set(styles), set(prompts.examples(look)), look)
            for style, card in styles.items():
                self.assertEqual(len(card), 3, f"{look}/{style}")
                self.assertTrue(all(8 <= len(part) < 190 for part in card), f"{look}/{style}")

    def test_no_two_styles_are_sold_for_the_same_moment(self):
        when = [card[0] for styles in prompts.cards().values() for card in styles.values()]
        self.assertEqual(len(when), len(set(when)))

    def test_every_look_in_the_studio_is_covered(self):
        import money
        import tech
        looks = {"paper", "casefile", "map"} | {"money-"+f for f in money.FAMILIES} | {"tech-"+f for f in tech.FAMILIES}
        self.assertEqual(set(prompts.MOOD), looks)

    def test_the_scene_in_every_prompt_is_a_brief_of_its_own(self):
        for look in prompts.MOOD:
            for style, (brief, scene) in prompts.examples(look).items():
                alone = prompts.brief_of(look, brief, scene)
                pc.validate(copy.deepcopy(alone))
                self.assertEqual(alone["scenes"][0]["start"], 0)
                self.assertAlmostEqual(alone["scenes"][0]["end"], scene["end"]-scene["start"], places=2)

    def test_the_clock_moves_but_places_and_figures_stay(self):
        made = prompts.from_zero({"style": "x", "start": 20, "end": 24, "open": 21, "at": [21, 22], "span": 22, "flash": [21.5],
                                  "items": [{"t": 22.5, "at": 23, "value": 21, "x": .5}, {"t": 23, "at": [23, 24]}]})
        self.assertEqual(made["open"], 1)
        self.assertEqual(made["at"], [21, 22])
        self.assertEqual(made["span"], 22)
        self.assertEqual(made["flash"], [1.5])
        self.assertEqual(made["items"], [{"t": 2.5, "at": 3, "value": 21, "x": .5}, {"t": 3, "at": [23, 24]}])

    def test_a_prompt_names_what_the_style_needs(self):
        for look in prompts.MOOD:
            data = prompts.load(look)
            for style in data["cards"]:
                text = prompts.prompt(look, style, "onions", data)
                self.assertIn("about onions", text)
                for need in data["using"]["needs"][style]:
                    self.assertIn(f"`{need}`", text, f"{look}/{style}")

    def test_helpers_are_searched_for_fields_too(self):
        self.assertIn("prefix", prompts.options("money-charts")["climb"])
        self.assertIn("grey", prompts.options("money-flow")["chain"])

    def test_pages_match_the_code(self):
        for name, text in prompts.pages().items():
            self.assertEqual((HERE/"prompts"/name).read_text(encoding="utf-8"), text, name+" is old. Run python aura.py prompts write")

    def test_links_in_the_index_lead_somewhere(self):
        text = (HERE/"prompts/INDEX.md").read_text(encoding="utf-8")
        links = re.findall(r"\(([\w-]+\.md)#(\w+)\)", text)
        self.assertEqual(len(links), 327)
        for page, style in links:
            self.assertIn(f"## `{style}`\n", (HERE/"prompts"/page).read_text(encoding="utf-8"))

    def test_finding_a_style_by_its_moment(self):
        for words, style in (("a plane from one city to another", "map/flight"), ("fake message", "tech-security/phish"), ("price falls hard", "money-charts/crash"),
                             ("document surfaces forgotten", "paper/crumple"), ("disappearance", "casefile/milk")):
            self.assertIn(style, [h["style"] for h in prompts.find(words)][:4], words)

    @unittest.skipUnless(browser(), "needs papercraft setup and Chromium")
    def test_a_paper_can_slide_in_at_the_start_of_a_film(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as play:
            chrome = play.chromium.launch(args=["--allow-file-access-from-files"])
            for style in ("newsprint", "recipe"):
                brief = prompts.brief_of("paper", *prompts.examples("paper")[style])
                for picture in brief["pictures"].values():
                    picture.pop("file")
                    picture.update(make="photo", colour=[90, 120, 150], size=[600, 800])
                page = chrome.new_page(viewport=dict(width=1080, height=1920))
                brief["faces"] = pc.fonts.faces(brief, None)
                page.goto(pc.look(brief)["page"].as_uri())
                page.evaluate("([b, a]) => boot(b, a)", [brief, pc.prepare(brief, None)])
                page.evaluate("seek(0, 1.5)")
                # The first box is the photograph behind, the second is the sheet of paper that slides in
                sheet = page.evaluate("getComputedStyle(document.querySelectorAll('.o')[1]).visibility")
                self.assertEqual(sheet, "visible", style)
            chrome.close()


if __name__ == "__main__":
    unittest.main()
