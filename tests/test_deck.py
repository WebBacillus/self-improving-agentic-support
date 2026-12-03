import importlib.util
import re
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("build_deck", ROOT / "docs/presentation/build_deck.py")
deck = importlib.util.module_from_spec(spec)
spec.loader.exec_module(deck)


@unittest.skipUnless(
    (ROOT / "artifacts/paired-run-v4/summary.json").is_file() and deck.SHOT.is_file() and deck.DIAGRAM.is_file(),
    "private run artifacts and deck assets required",
)
class DeckBuildTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with tempfile.TemporaryDirectory() as directory:
            cls.html = deck.build(Path(directory) / "deck.html").read_text()
        cls.data = deck.load()

    def test_builds_every_slide_with_print_css(self):
        self.assertEqual(self.html.count('<section class="slide"'), len(deck.SLIDES))
        self.assertIn("@page{size:1280px 720px", self.html)

    def test_every_guideline_topic_is_named_on_a_slide(self):
        kickers = re.findall(r'<div class=kicker>(.*?)</div>', self.html)
        for number, name in deck.TOPICS.items():
            expected = deck.e(f"{number} · {name}")
            self.assertTrue(any(k.startswith(expected) for k in kickers), name)
        self.assertEqual(len(deck.SLIDES), 26)
        self.assertEqual(sum(1 for _, _, appx in deck.DECK if not appx), 13)

    def test_agenda_lists_where_each_topic_lives(self):
        for number, slides in deck.topic_map().items():
            self.assertTrue(slides, deck.TOPICS[number])

    def test_no_external_urls(self):
        self.assertIsNone(re.search(r"https?://", self.html))
        self.assertNotIn("pilot", self.html.lower())

    def test_headline_numbers_match_summary(self):
        linked = self.data["summary"]["later_linked"]
        harm = self.data["summary"]["harm"]
        self.assertIn(f'Evidence found: {linked["static"]["evidence_hit_rate"]} → {linked["self_improving"]["evidence_hit_rate"]}', self.html)
        self.assertIn(f'{linked["static"]["mean_reciprocal_rank"]:.3f} → {linked["self_improving"]["mean_reciprocal_rank"]:.3f}', self.html)
        self.assertIn(f'Controls: {len(harm["harmed_control_cases"])} of {len(harm["control_cases"])} harmed', self.html)
        for removed in ("Proposal targets", "Repeated", "repeated-error", "not met", "Diagnosis Accuracy", "same answers", "diagnosis_accuracy"):
            self.assertNotIn(removed, self.html)


if __name__ == "__main__":
    unittest.main()
