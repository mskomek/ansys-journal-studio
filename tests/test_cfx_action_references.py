"""CFX-Pre examples establish action names without a complete signature."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.gui.command_edit_model import draft_comment
from ansys_journal_studio.gui.command_insertion import _document_dialect


def test_cfx_actions_do_not_inherit_cfd_post_signatures():
    rows = {row["command_path"]: row for row in load_pack("cfx", "25.2")["commands"]}
    for row in rows.values():
        assert row["parameter_status"] == "unknown"
        assert not render_command(row).ready
        assert _document_dialect(row) == "cfx-pre-session"
        assert draft_comment(row).startswith("# Unverified command:")
    assert rows[">gtmImport"]["extensions"]["observed_argument_names"] == [
        "filename", "type", "genOpt", "units", "nameStrategy"
    ]
