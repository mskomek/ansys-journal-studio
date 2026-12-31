"""Runtime language selection from matched English and Turkish catalogs."""

from __future__ import annotations

import json
from importlib.resources import files

_language = "en"
_catalogs: dict[str, dict[str, str]] = {}
_FALLBACK_KEYS = {
    "button.cancel": "action.cancel_close",
}
_TOOLBAR_LABELS = {
    "en": {
        "action.lint": "Lint",
        "action.new_template": "Templates",
        "action.commands": "Commands",
    },
    "tr": {
        "action.lint": "Lint",
        "action.new_template": "Şablonlar",
        "action.commands": "Komutlar",
    },
}


def catalog(language: str) -> dict[str, str]:
    if language not in _catalogs:
        path = files("ansys_journal_studio").joinpath("locales", f"{language}.json")
        _catalogs[language] = json.loads(path.read_text(encoding="utf-8"))
    return _catalogs[language]


def set_language(language: str) -> None:
    global _language
    if language not in {"en", "tr"}:
        raise ValueError(f"unsupported language {language!r}")
    _language = language


def language() -> str:
    return _language


def text(key: str) -> str:
    entries = catalog(_language)
    if key in entries:
        return entries[key]
    alias = _FALLBACK_KEYS.get(key)
    return entries.get(alias, key) if alias else key


def toolbar_label(key: str) -> str:
    return _TOOLBAR_LABELS.get(_language, _TOOLBAR_LABELS["en"]).get(key, text(key))
