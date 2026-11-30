"""Write the deck in the Engrami format (`engrami/1`), from the same build as the Anki package.

The notes, their GUIDs, the notetypes (ids, names, fields, templates, CSS) and the deck tree
come from `build.py` unchanged: a learner who installed the `.apkg` keeps every card and its
review history when the Engrami add-on takes the deck over (it recognizes the notes by GUID
and the notetypes by their Anki id).
"""

from __future__ import annotations

import json
from pathlib import Path

import genanki

from diving_anki.build import (
    BuildResult,
    fill_fields,
    load_models,
    load_ui,
)
from diving_anki.ids import ROOT_DECK_ID, ROOT_DECK_NAME

DECK_ID = "diving-theory"
EDITION = "fr"
DESCRIPTION = (
    "Théorie de plongée des niveaux 2, 3 et 4 (cursus FFESSM) : réglementation, physique, "
    "prévention des accidents, désaturation, matériel et préparation de la plongée."
)
HOMEPAGE = "https://github.com/NayanChauveau/diving-anki"
LICENSE = "CC-BY-SA-4.0"
ICON = "🤿"


def _notetype(slug: str, model: genanki.Model) -> dict[str, object]:
    return {
        "id": slug,
        "anki_id": model.model_id,
        "name": model.name,
        "kind": "cloze" if model.model_type == genanki.Model.CLOZE else "standard",
        "fields": [f["name"] for f in model.fields],
        "templates": [
            {"name": t["name"], "front": t["qfmt"], "back": t["afmt"]} for t in model.templates
        ],
        "css": model.css,
    }


def _relative(deck: str) -> str:
    """Deck path under the root deck, as the format expects (`""` is the root itself)."""
    if deck == ROOT_DECK_NAME:
        return ""
    prefix = ROOT_DECK_NAME + "::"
    if not deck.startswith(prefix):
        raise ValueError(f"note deck {deck!r} is outside {ROOT_DECK_NAME!r}")
    return deck[len(prefix) :]


def compiled_deck(result: BuildResult, *, templates: Path, version: str) -> dict[str, object]:
    models = load_models(templates)
    ui_fr = load_ui(templates, "fr")
    for note in result.notes:
        fill_fields(note, ui_fr=ui_fr)
    settings = json.loads((templates.parent / "config" / "study.json").read_text())
    used = sorted({note.model for note in result.notes})
    notes: list[dict[str, object]] = []
    for note in result.notes:
        names = [f["name"] for f in models[note.model].fields]
        notes.append(
            {
                "guid": note.guid,
                "notetype": note.model,
                "deck": _relative(note.deck),
                "fields": dict(zip(names, note.fields, strict=True)),
                "tags": list(note.tags),
            }
        )
    return {
        "format": "engrami/1",
        "deck": {
            "id": DECK_ID,
            "edition": EDITION,
            "name": ROOT_DECK_NAME,
            "description": DESCRIPTION,
            "language": ["fr"],
            "icon": ICON,
            "homepage": HOMEPAGE,
            "license": LICENSE,
            "version": version,
            "generator": "diving-anki",
            "anki_id": ROOT_DECK_ID,
            "options": {
                "new_per_day": settings["new_cards_per_day"],
                "reviews_per_day": settings["reviews_per_day"],
            },
        },
        "notetypes": [_notetype(slug, models[slug]) for slug in used],
        "notes": notes,
        "media": [],
    }


def write_engrami(result: BuildResult, *, templates: Path, out_dir: Path, version: str) -> Path:
    """Write `<out_dir>/<edition>/deck.json` and return its path."""
    deck = compiled_deck(result, templates=templates, version=version)
    path = out_dir / EDITION / "deck.json"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(deck, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    return path
