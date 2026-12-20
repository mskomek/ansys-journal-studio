"""Check fixed-column AQWA formatting and evidence requirements."""

import pytest

from ansys_journal_studio.core.commands.aqwa import serialize_glob_record


def format_record(path="DPTH", end=True, user_id=None, value=1000.0, evidence=True):
    prompts = [({"name": name}, item, False) for name, item in (
        ("End", end), ("UserId", user_id), ("Value", value)
    )]
    return serialize_glob_record(path, prompts, {"record_layout": "glob-f10", "zero_uses_default": True, "units": "SI"},
                                 lambda _field: evidence)


def test_fixed_columns():
    line = format_record(user_id="AB", value=12.5)
    assert line[1:4] == "END"
    assert line[4:6] == "AB"
    assert line[6:10] == "DPTH"
    assert line[10:20] == "      12.5"
    assert format_record("DENS", False, None, 1025.0)[1:4] == "   "


@pytest.mark.parametrize("options", [
    {"path": "OTHER"}, {"value": 0}, {"value": float("inf")}, {"value": 12345678901},
    {"user_id": "A\n"}, {"evidence": False}, {"end": "yes"},
])
def test_invalid_record_is_rejected(options):
    with pytest.raises(ValueError):
        format_record(**options)
