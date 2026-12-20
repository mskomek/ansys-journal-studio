"""Normalize legacy GUI dialect labels to engine dialect identifiers."""


def canonical_dialect(dialect):
    return {"mechanical": "mechanical-python", "spaceclaim": "spaceclaim-python",
            "sysc": "sysc-python"}.get(dialect, dialect)


def product_for_dialect(dialect):
    return {
        "fluent": "fluent", "mapdl": "mechanical-apdl", "ccl": "cfx",
        "cfx-pre-session": "cfx", "cfd-post-session": "cfd-post",
        "icem-replay-tcl": "icem",
        "turbo-grid-session": "turbo-grid",
        "workbench": "workbench", "mechanical-python": "mechanical",
        "spaceclaim-python": "spaceclaim", "aedt-python": "aedt",
        "aqwa-input": "aqwa", "sysc-python": "system-coupling",
    }.get(canonical_dialect(dialect))
