"""Check documented TurboGrid session actions."""

from ansys_journal_studio.core.commands.packs import load_pack
from ansys_journal_studio.core.commands.render import render_command
from ansys_journal_studio.gui.command_insertion import _document_dialect
from ansys_journal_studio.gui.document_dialects import product_for_dialect


def test_turbo_grid_session_actions():
    rows = {row["command_path"]: row for row in load_pack("turbo-grid", "25.2")["commands"]}
    mesh = render_command(rows[">mesh"])
    assert mesh.text == ">mesh\n"
    assert any("Topology" in warning for warning in mesh.warnings)
    assert render_command(rows[">saveblade"], {"filename": "out.inf"}).text == (
        ">saveblade filename=out.inf\n"
    )
    assert render_command(rows[">tetin"], {"filename": "out.tin"}).text == ">tetin filename=out.tin\n"
    save = rows[">savemesh"]
    assert save["parameter_status"] == "partial"
    assert save["extensions"]["documented_fields"][0]["name"] == "onefile"
    assert any("full signature" in w for w in render_command(
        save, {"filename": "out.gtm", "solver": "cfx5"}
    ).warnings)
    assert render_command(save, {"filename": "out.gtm", "solver": "cfx5"}).text == (
        ">savemesh filename=out.gtm, solver=cfx5\n"
    )
    assert not render_command(save, {"filename": "out.gtm", "solver": "unknown"}).ready
    assert not render_command(save, {"filename": "out.gtm\n>quit", "solver": "cfx5"}).ready
    assert _document_dialect(save) == "turbo-grid-session"
    assert product_for_dialect("turbo-grid-session") == "turbo-grid"


def test_turbo_grid_state_and_session_actions():
    rows = {row["command_path"]: row for row in load_pack("turbo-grid", "25.2")["commands"]}
    assert render_command(rows[">readsession"]).text == ">readsession\n"
    assert render_command(rows[">readsession"], {"filename": "run.tse"}).text == (
        ">readsession filename=run.tse\n"
    )
    state = rows[">savestate"]
    assert render_command(state).provenance == {"mode": "omitted", "filename": "omitted"}
    assert render_command(state, {"filename": "out.tst"}).text == ">savestate filename=out.tst\n"
    assert render_command(state, {"mode": "overwrite", "filename": "out.tst"}).text == (
        ">savestate mode=overwrite, filename=out.tst\n"
    )
    assert not render_command(state, {"mode": "append"}).ready


def test_turbo_documented_subset_remains_unresolved():
    from ansys_journal_studio.core.commands.coverage import coverage_report

    rows = load_pack("turbo-grid", "25.2")["commands"]
    report = coverage_report(rows)
    assert report["scopes"][0]["documented_action_subsets"] == 1
    assert any(row["command_id"] == "turbo-grid.25r2.savemesh" for row in report["unresolved"])


def test_turbo_grid_positional_and_reference_actions():
    rows = {row["command_path"]: row for row in load_pack("turbo-grid", "25.2")["commands"]}
    assert render_command(rows[">print"]).text == ">print\n"
    assert render_command(rows[">print"], {"filename": "out.jpg"}).text == ">print out.jpg\n"
    assert render_command(rows[">chart"], {"objectname": "Chart1"}).text == ">chart Chart1\n"
    assert render_command(rows[">delete"], {"objectnamelist": ["Chart1", "Chart2"]}).text == (
        ">delete Chart1, Chart2\n"
    )
    assert not render_command(rows[">delete"], {"objectnamelist": ["Chart1\n>quit"]}).ready
    assert render_command(rows[">session stop"]).text == ">session stop\n"
    for name in (">calculate", ">readstate", ">session start"):
        assert rows[name]["parameter_status"] == "partial"
        assert not render_command(rows[name]).ready
