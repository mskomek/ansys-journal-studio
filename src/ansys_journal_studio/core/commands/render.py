"""Render only complete, source-backed command descriptions."""

from dataclasses import dataclass, field

from .prompts import has_evidence, resolve_prompts
from .serializers import python_value, serialize
from .tui_inline import inline_values
from .validation import validate_command


@dataclass(frozen=True)
class RenderResult:
    text: str = ""
    errors: tuple[str, ...] = ()
    warnings: tuple[str, ...] = ()
    provenance: dict[str, str] = field(default_factory=dict)

    @property
    def ready(self) -> bool:
        return bool(self.text) and not self.errors


def render_command(command: dict, supplied: dict | None = None) -> RenderResult:
    errors = validate_command(command)
    if errors:
        return RenderResult(errors=tuple(errors))
    if command["kind"] != "executable":
        return RenderResult(errors=("command or signature is unverified",))
    if command["verification_status"] not in ("documented", "runtime"):
        return RenderResult(errors=("command has no verified source evidence",))
    required = ("command_path", "kind", "parameter_status", "prompts")
    missing = [field for field in required if not has_evidence(command, field)]
    if command["parameter_status"] == "partial" and command.get("extensions", {}).get("tui_inline_form"):
        if any(not has_evidence(command, field) for field in ("command_path", "kind")):
            return RenderResult(errors=("inline example evidence missing",))
        try:
            values, provenance = inline_values(command, supplied or {})
            text = serialize(command["language"], command["command_path"], values, {}, lambda _: False)
        except ValueError as exc:
            return RenderResult(errors=(str(exc),))
        return RenderResult(text, warnings=("Documented inline example only. Native prompts and defaults remain unverified.",),
                            provenance=provenance)
    documented_subset = (command["language"] in ("turbo-grid-ccl", "system-coupling")
                         and command.get("extensions", {}).get("documented_subset") is True
                         and has_evidence(command, "extensions.documented_subset"))
    if command["parameter_status"] != "complete" and not documented_subset:
        return RenderResult(errors=("command or signature is unverified",))
    if missing:
        return RenderResult(errors=("missing evidence: " + ", ".join(missing),))
    language = command["language"]
    if language == "aqwa-record" and command["product_id"] != "aqwa":
        return RenderResult(errors=("AQWA record adapter requires AQWA",))
    if language == "tui" and command["product_id"] != "fluent":
        return RenderResult(errors=("TUI adapter is limited to Fluent",))
    if language == "apdl" and command["product_id"] not in ("mapdl", "mechanical-apdl"):
        return RenderResult(errors=("APDL adapter requires MAPDL",))
    extensions = command.get("extensions", {})
    if language == "icem-tcl" and command["product_id"] != "icem":
        return RenderResult(errors=("ICEM Tcl adapter requires ICEM",))
    if language == "turbo-grid-ccl" and command["product_id"] != "turbo-grid":
        return RenderResult(errors=("TurboGrid adapter requires TurboGrid",))
    if language == "cfd-post" and command["product_id"] != "cfd-post":
        return RenderResult(errors=("CFD-Post adapter requires CFD-Post",))
    if language == "system-coupling" and (
        command["product_id"] != "system-coupling"
        or extensions.get("call_style") != "keyword"
        or not has_evidence(command, "extensions.call_style")
    ):
        return RenderResult(errors=("System Coupling keyword syntax is not documented",))
    if language in ("python", "scheme"):
        styles = {"positional", "keyword"} if language == "python" else {"positional"}
        if (extensions.get("call_style") not in styles
                or not has_evidence(command, "extensions.call_style")):
            return RenderResult(errors=("call syntax is not documented",))
    names = {item["name"] for item in command["parameters"]}
    prompted = {item["parameter"] for item in command.get("prompts", [])}
    if names != prompted:
        return RenderResult(errors=("parameter and prompt coverage differs",))
    values, provenance, errors = resolve_prompts(command, supplied or {})
    if errors:
        return RenderResult(errors=tuple(errors), provenance=provenance)
    try:
        text = serialize(language, command["command_path"], values, extensions,
                         lambda field: has_evidence(command, field))
        if "result_binding" in extensions:
            if language != "python" or not has_evidence(command, "extensions.result_binding"):
                raise ValueError("result binding is not documented for this language")
            binding = python_value("reference", extensions["result_binding"])
            text = f"{binding} = {text}"
    except ValueError as exc:
        return RenderResult(errors=(str(exc),), provenance=provenance)
    warnings = () if command["verification_status"] == "runtime" else (
        "Documented syntax has not been verified in a runtime session.",
    )
    if language == "aqwa-record":
        warnings += ("AQWA scalar values use SI units. END belongs on the last record of the category.",)
    if documented_subset:
        warnings += ("Only the documented action form is supported. The full signature remains unverified.",)
    if has_evidence(command, "preconditions"):
        warnings += tuple(command.get("preconditions", ()))
    return RenderResult(text, warnings=warnings, provenance=provenance)
