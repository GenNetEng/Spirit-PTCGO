import types
import unittest
import uuid

from spirit.game.attributes import DeckFormat
from spirit.game.decks.validation import DeckValidator, card_display_name
from spirit.game.models.card import Card
from spirit.game.scripts.cards import loader as card_loader


def as_card(definition):
    archetype = definition.to_archetype_dict()
    return Card(archetype["guid"], archetype["key"], archetype["attributes"],
                archetype.get("display_name"), archetype.get("searchable_by", []),
                definition.subtypes)


class VUnionCopyLimitTests(unittest.TestCase):
    """The four pieces share one name, so they share one 4-copy limit (rulebook p.30)."""

    @classmethod
    def setUpClass(cls):
        card_loader.load_all()
        # Built from the piece scripts, so these tests don't depend on the combined card loading.
        cls.pieces = [
            as_card(card_loader.definitions[f"Promo_SWSH/MewtwoVUNION_{number}"])
            for number in (159, 160, 161, 162)
        ]
        cls.water = next(
            card for card in card_loader.cards
            if card.key == "Free_Energy"
            and card_display_name(card) == "Water Energy"
        )
        cls.registry = types.SimpleNamespace(
            cards_by_guid={card.guid: card for card in [*cls.pieces, cls.water]})

    def failure_types(self, pieces):
        cards = [piece.guid for piece in pieces]
        cards.extend([self.water.guid] * (60 - len(cards)))
        deck = {
            "deckID": str(uuid.uuid4()),
            "deckName": "V-UNION Test",
            "piles": {"deck": cards},
        }
        row = DeckValidator(deck, card_registry=self.registry).validate(
            [DeckFormat.UNLIMITED.value])[0]
        return {detail["failureType"] for detail in row["results"]}

    def test_one_of_each_piece_is_within_the_limit(self):
        failures = self.failure_types(self.pieces)
        self.assertNotIn("MustNotContain", failures)
        self.assertNotIn("MaxDuplicates", failures)

    def test_two_of_each_piece_exceeds_the_limit(self):
        self.assertIn("MaxDuplicates", self.failure_types(self.pieces * 2))

    def test_five_of_one_piece_exceeds_the_limit(self):
        self.assertIn("MaxDuplicates", self.failure_types(self.pieces[:1] * 5))


if __name__ == "__main__":
    unittest.main()
