import pytest

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


@pytest.mark.parametrize("name", ["PrintSetup", "Initialize", "Step", "CreateRestartPoint", "Shutdown"])
def test_interactive_bare_forms(name):
    pack = load_pack("system-coupling", "25.2")
    row = next(row for row in pack["commands"] if row["command_path"] == name)
    result = render_command(row)
    assert result.text == f"{name}()\n"
    assert result.warnings
    assert row["parameter_status"] == "partial"
    assert not render_command(row, {"Count": 3}).ready
