from __future__ import annotations

import ast
import json
import re
from pathlib import Path

from ansys_journal_studio.core.ansys_lint.cli import main
from ansys_journal_studio.gui import i18n

ROOT = Path(__file__).resolve().parents[1]
FIXTURES = ROOT / "tests" / "fixtures"


def test_cli_json_output_and_failure_exit(capsys):
    code = main([str(FIXTURES / "mapdl_unbalanced_block.dat"), "--dialect", "mapdl", "--format", "json"])
    assert code != 0
    report = json.loads(capsys.readouterr().out)
    assert report["files"]
    assert isinstance(report["summary"], dict)


def test_locale_catalogs_have_matching_translated_keys():
    english = json.loads((ROOT / "src/ansys_journal_studio/locales/en.json").read_text(encoding="utf-8"))
    turkish = json.loads((ROOT / "src/ansys_journal_studio/locales/tr.json").read_text(encoding="utf-8"))
    assert english.keys() == turkish.keys()
    assert len(english) >= 50
    assert all(isinstance(value, str) and value.strip() for value in english.values())
    assert all(isinstance(value, str) and value.strip() for value in turkish.values())

    referenced = set()
    pattern = re.compile(r"\bi18n\.text\(\s*([\"'])([^\"']+)\1")
    for path in (ROOT / "src/ansys_journal_studio/gui").rglob("*.py"):
        referenced.update(pattern.findall(path.read_text(encoding="utf-8")))
    referenced = {key for _quote, key in referenced}
    assert referenced <= english.keys(), sorted(referenced - english.keys())

    i18n.set_language("tr")
    assert i18n.text("app.title") == turkish["app.title"]
    i18n.set_language("en")


def test_source_has_no_host_namespace_wx_core_or_network_imports():
    source = ROOT / "src/ansys_journal_studio"
    core = source / "core"
    forbidden = re.compile(
        r"(?m)^\s*(?:from\s+|import\s+)(?:hpc_gui(?:\.[\w.]+)?|socket|requests|httpx|"
        r"paramiko|ftplib|urllib\.request(?:\.[\w.]+)?|urllib\.error(?:\.[\w.]+)?)(?:\s|,|\b)"
    )
    network_modules = ("socket", "requests", "httpx", "paramiko", "ftplib", "urllib.request", "urllib.error")
    for path in source.rglob("*.py"):
        source_text = path.read_text(encoding="utf-8")
        assert not forbidden.search(source_text), path
        if path.is_relative_to(core):
            assert not re.search(r"(?m)^\s*(?:from\s+|import\s+)wx(?:\.[\w.]+)?(?:\s|,|\b)", source_text), path
        tree = ast.parse(source_text)
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                modules = [alias.name for alias in node.names]
            elif isinstance(node, ast.ImportFrom):
                modules = [node.module or ""]
            else:
                continue
            assert not any(name == "hpc_gui" or name.startswith("hpc_gui.") for name in modules), path
            if path.is_relative_to(core):
                assert not any(name == "wx" or name.startswith("wx.") for name in modules), path
            assert not any(name == item or name.startswith(item + ".")
                           for name in modules for item in network_modules), path


def test_python_sources_stay_under_architecture_limit():
    roots = (ROOT / "src", ROOT / "tests")
    long_files = [str(path.relative_to(ROOT)) for base in roots for path in base.rglob("*.py")
                  if len(path.read_text(encoding="utf-8").splitlines()) > 450]
    assert not long_files, long_files

