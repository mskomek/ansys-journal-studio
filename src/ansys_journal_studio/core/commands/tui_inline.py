"""Render a small set of explicitly documented Fluent inline examples."""

from .prompts import has_evidence
from .values import validate_value


_FORMS = {
    "/file/read-case": ("FileName", "path"),
    "/file/set-tui-version": ("Version", "string"),
    "/solve/iterate": ("Iterations", "integer"),
    "/solve/initialize/hyb-initialization": None,
}


def inline_values(command, supplied):
    """Validate an example form without claiming a native prompt sequence."""
    path = command["command_path"]
    if (command["product_id"] != "fluent" or command["language"] != "tui"
            or path not in _FORMS or command.get("extensions", {}).get("tui_inline_form") != "example"
            or not has_evidence(command, "extensions.tui_inline_form")):
        raise ValueError("no documented inline example for this command")
    form = _FORMS[path]
    parameters = command["parameters"]
    if form is None:
        if parameters or supplied:
            raise ValueError("this example takes no inline arguments")
        return [], {}
    name, kind = form
    if (len(parameters) != 1 or parameters[0]["name"] != name or parameters[0]["type"] != kind
            or not has_evidence(command, f"parameters.{name}.type")):
        raise ValueError("inline argument evidence is incomplete")
    if set(supplied) != {name}:
        raise ValueError(f"{name}: explicit value required; no prompt default is known")
    value = supplied[name]
    problem = validate_value(parameters[0], value)
    if path == "/file/set-tui-version" and value != command["version_id"]:
        raise ValueError("the documented example requires the selected release version")
    if problem or (kind == "integer" and value <= 0) or (kind == "path" and not value):
        raise ValueError(f"{name}: {problem or 'value must be nonempty and positive where applicable'}")
    return [(parameters[0], value, False)], {name: "user"}
