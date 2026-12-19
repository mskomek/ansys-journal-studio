import json

import pytest

from ansys_journal_studio.core.commands.mapdl_dictionary import add_dictionary_names
from ansys_journal_studio.core.commands.packs import DATA_ROOT, load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_dictionary_names_do_not_imply_signatures():
    index = json.loads((DATA_ROOT / "packs/mechanical-apdl/25.2/dictionary.json").read_text(
        encoding="utf-8"
    ))
    pack = load_pack("mechanical-apdl", "25.2")
    rows = {row["command_path"]: row for row in pack["commands"]}
    assert set(index["labels"]) <= rows.keys()
    added = [row for row in rows.values()
             if any(s["source_id"] == "mapdl-25r2-command-dictionary" for s in row["sources"])]
    assert added
    assert all(row["parameter_status"] == "unknown" and not render_command(row).ready
               for row in added)


def test_invalid_dictionary_is_rejected():
    index = {"schema_version": 1, "release": "25.2", "labels": [["invalid"]]}
    with pytest.raises(ValueError, match="labels"):
        add_dictionary_names({"commands": []}, index)
