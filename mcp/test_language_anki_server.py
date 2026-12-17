import asyncio
import json
import unittest

from language_anki_server import (
    check_cards, _context, skill_resource, scenes_resource, rules_resource,
    get_flashcard_skill, get_flashcard_rules, get_language_profile,
    prepare_flashcard_task, ruleset_revision, healthz,
)


class Checks(unittest.TestCase):
    def card(self, **kw):
        card = {"concept_id": "direction", "card_type": "grammar_pattern",
                "learning_target": "direction suffix",
                "front": "Okul___ gidiyorum. (to school)", "back": "-a",
                "example": "Okula gidiyorum.", "examples_known": True}
        card.update(kw)
        return card

    def codes(self, cards, **kw):
        return {x["code"] for x in check_cards(cards, **kw)["issues"]}

    def test_turkish_no_profile(self):
        report = check_cards([self.card()])
        self.assertEqual(report["formal_errors"], 0)
        self.assertFalse(report["import_ready"])
        self.assertIn("grammar_usage", report["coverage"][0]["not_in_submitted_batch"])

    def test_arbitrary_language(self):
        self.assertIn("Finnish", _context("Hei", "Finnish", "English"))
        self.assertIn("Swahili", _context("Habari", "Swahili", "German"))

    def test_terminology(self):
        self.assertIn("terminology", self.codes([self.card(front="What is the technical term for this?")]))

    def test_pair_count(self):
        self.assertIn("pair_count", self.codes([self.card(card_type="contrast", items=["a", "b", "c"])]))

    def test_audio_generic_vs_profile(self):
        c = self.card(card_type="pronunciation", audio={
            "voice": "Native speaker 1", "label": "Listen", "placement": "back",
            "combined": True, "pause_seconds": 0.4, "asset": "verified.wav", "asset_verified": True})
        self.assertNotIn("voice", self.codes([c]))
        self.assertNotIn("audio_pause", self.codes([c]))
        self.assertIn("voice", self.codes([c], profile="mandarin-original"))
        self.assertIn("audio_pause", self.codes([c], profile="mandarin-original"))

    def test_listening(self):
        self.assertIn("listening_audio", self.codes([self.card(card_type="listening", audio={
            "voice": "Speaker", "label": "Audio", "placement": "back"})]))

    def test_resources(self):
        self.assertIn("name: language-anki", skill_resource())
        self.assertIn("Turkish", scenes_resource())


    def test_practical_rules_are_served(self):
        self.assertEqual(get_flashcard_skill(), skill_resource())
        self.assertEqual(get_flashcard_rules(), rules_resource())
        self.assertIn("Recognition after reveal does not count as recall", get_flashcard_skill())
        self.assertIn("Three findings worth applying", get_flashcard_rules())
        self.assertIn("Refold", get_flashcard_rules())
        self.assertIn("Fluent Forever", get_flashcard_rules())
        context = prepare_flashcard_task("three books", "Mandarin", "English")
        self.assertIn("gray example box", context)
        self.assertIn("short rule or function as the main answer", context)
        self.assertNotIn("## 11. Vertiefung", get_language_profile("mandarin-original"))

    def test_health_reports_actual_ruleset(self):
        response = asyncio.run(healthz(None))
        data = json.loads(response.body)
        self.assertEqual(data["status"], "ok")
        self.assertEqual(data["ruleset_revision"], ruleset_revision())
        self.assertRegex(data["ruleset_revision"], r"^[0-9a-f]{64}$")


if __name__ == "__main__":
    unittest.main()
