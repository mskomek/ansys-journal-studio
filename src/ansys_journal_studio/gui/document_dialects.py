"""Normalize legacy GUI dialect labels to engine dialect identifiers."""


def canonical_dialect(dialect):
    return {"mechanical": "mechanical-python", "spaceclaim": "spaceclaim-python",
            "sysc": "sysc-python"}.get(dialect, dialect)
