from __future__ import annotations

import hashlib
import importlib
import importlib.util
import json
import sys
import tomllib
from pathlib import Path

from ansys_journal_studio.plugin_export import export_payload
from ansys_journal_studio import __version__
from ansys_journal_studio.core.ansys_lint import PLUGIN_VERSION


def test_export_contract_loads_with_the_host_engine_pattern(tmp_path):
    payload = export_payload(tmp_path / "ansys-payload")
    manifest = json.loads((payload / "manifest.json").read_text(encoding="utf-8"))
    project = tomllib.loads((Path(__file__).parents[1] / "pyproject.toml").read_text(encoding="utf-8"))
    assert manifest["id"] == "org.hpcclient.ansyslint"
    assert manifest["plugin_api"] == 2
    assert manifest["version"] == "0.4.0"
    assert project["project"]["version"] == __version__ == PLUGIN_VERSION == manifest["version"]
    assert manifest["entrypoints"]["linter_engine"] == "engine/ansys_lint/__init__.py"
    changelog_path = payload / "CHANGELOG.md"
    assert changelog_path.is_file()
    changelog = changelog_path.read_text(encoding="utf-8")
    assert "## 0.4.0" in changelog
    assert "## 0.3.0" in changelog
    assert "## 0.2.0" in changelog
    for claim in (
        "Fluent linter version-boundary rules",
        "MAPDL literal lint",
        "`SAVE`/`RESUME` serialization",
        "W01–W05, W14, and W16",
        "7,211 command records",
        "14 ANSYS products × 4 releases",
        "PyAnsys API evidence",
        "runtime status is `NOT_RUN`",
        "Plugin API v2 payload export",
    ):
        assert claim in changelog
    changelog_entry = next(item for item in manifest["files"] if item["path"] == "CHANGELOG.md")
    assert changelog_entry["role"] == "documentation"
    assert changelog_entry["sha256"] == hashlib.sha256(changelog_path.read_bytes()).hexdigest()
    for entry in manifest["files"]:
        data = (payload / entry["path"]).read_bytes()
        assert len(data) == entry["size"]
        assert hashlib.sha256(data).hexdigest() == entry["sha256"]

    engine_path = payload / manifest["entrypoints"]["linter_engine"]
    module_name = "_hpc_gui_trusted_org_hpcclient_ansyslint_contract"
    spec = importlib.util.spec_from_file_location(
        module_name, engine_path, submodule_search_locations=[str(engine_path.parent)]
    )
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    try:
        spec.loader.exec_module(module)
        descriptor = module.create_plugin()
        engine_api = importlib.import_module(f"{module_name}.api")
        fixture = Path(__file__).parent / "fixtures" / "ansys" / "fluent_missing_version.jou"
        result = engine_api.lint_text(
            fixture.read_text(encoding="utf-8"),
            file_name=fixture.name,
            options=module.LintOptions(dialect_override="fluent"),
        )
        assert descriptor["id"] == manifest["id"]
        assert callable(descriptor["page_factory"])
        assert any(item.code == "FLUENT_VERSION_MISSING" for item in result.diagnostics)
    finally:
        for name in tuple(sys.modules):
            if name == module_name or name.startswith(module_name + "."):
                sys.modules.pop(name, None)


def test_export_cli_entrypoint_accepts_out_directory(tmp_path):
    from ansys_journal_studio.plugin_export import main

    result = main(["--out", str(tmp_path / "cli-payload")])
    assert result == 0
    assert (tmp_path / "cli-payload" / "manifest.json").is_file()
