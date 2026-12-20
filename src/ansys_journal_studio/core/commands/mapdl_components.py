"""Check documented MAPDL component selection argument relationships."""


def validate_component_selection(path, prompts, extensions, has_evidence):
    if extensions.get("apdl_rule") != "component-selection":
        return
    if path != "CMSEL" or not has_evidence("extensions.apdl_rule"):
        raise ValueError("component selection rules require CMSEL evidence")
    values = {parameter["name"]: value for parameter, value, _ in prompts}
    selection, name, entity = (values.get(key) for key in ("Type", "Name", "Entity"))
    if name and (selection not in {"S", "R", "A", "U"} or entity or name.upper() == "P"):
        raise ValueError("component name requires S, R, A or U and a blank entity; picking is GUI-only")
