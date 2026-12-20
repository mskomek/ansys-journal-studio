"""Verify source-backed MAPDL solution settings and unresolved defaults."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command


def test_documented_solution_settings():
    rows = {r["command_path"]: r for r in load_pack("mechanical-apdl", "25.2")["commands"]}
    for name, text in (("PSTRES", "PSTRES,OFF\n"), ("ERESX", "ERESX,DEFA\n"),
                       ("TREF", "TREF,0.0\n")):
        assert render_command(rows[name]).text == text
        assert not render_command(rows[name], {"unknown": 1}).ready
    assert render_command(rows["ERESX"], {"Key": "NO"}).text == "ERESX,NO\n"
    for name in ("LUMPM", "TUNIF", "RSYS", "EQSLV", "SSTIF"):
        assert not render_command(rows[name]).ready
