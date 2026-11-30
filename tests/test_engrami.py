"""The Engrami output carries the exact identity of the Anki package (history is kept)."""

from pathlib import Path

import pytest

from diving_anki.build import load_models, prepare
from diving_anki.engrami import compiled_deck
from diving_anki.ids import ROOT_DECK_ID, ROOT_DECK_NAME
from diving_anki.load import load_cards
from diving_anki.paths import cards_dir, templates_dir

ROOT = Path(__file__).resolve().parents[1]


def build() -> tuple[dict[str, object], object]:
    result = prepare(load_cards(cards_dir(ROOT)), "combined")
    deck = compiled_deck(result, templates=templates_dir(ROOT), version="test")
    return deck, result


def test_same_guids_notetypes_and_root_deck_as_the_package():
    deck, result = build()
    notes = deck["notes"]
    assert isinstance(notes, list)
    assert [n["guid"] for n in notes] == [n.guid for n in result.notes]  # type: ignore[attr-defined]
    models = load_models(templates_dir(ROOT))
    for notetype in deck["notetypes"]:  # type: ignore[union-attr]
        model = models[notetype["id"]]
        assert notetype["anki_id"] == model.model_id
        assert notetype["name"] == model.name
        assert notetype["fields"] == [f["name"] for f in model.fields]
    info = deck["deck"]
    assert info["anki_id"] == ROOT_DECK_ID and info["name"] == ROOT_DECK_NAME  # type: ignore[index]


def test_passes_the_engrami_checker():
    check = pytest.importorskip("engrami.format", reason="engrami library (dev extra)")
    deck, _ = build()
    assert check.check_deck(deck) == []
