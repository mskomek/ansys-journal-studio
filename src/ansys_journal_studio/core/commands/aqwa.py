"""Format the documented AQWA GLOB scalar records in fixed columns."""

import re


def serialize_glob_record(path, prompts, extensions, has_evidence):
    if (extensions.get("record_layout") != "glob-f10"
            or not has_evidence("extensions.record_layout")
            or extensions.get("units") != "SI"
            or not has_evidence("extensions.units")
            or not has_evidence("extensions.zero_uses_default")
            or extensions.get("zero_uses_default") is not True):
        raise ValueError("AQWA record layout and default behavior require evidence")
    if path not in {"DPTH", "DENS", "ACCG"}:
        raise ValueError("unsupported AQWA GLOB record")
    if any(repeat for _, _, repeat in prompts):
        raise ValueError("repeat fields are unsupported for AQWA records")
    values = {parameter["name"]: value for parameter, value, _ in prompts}
    if set(values) != {"End", "UserId", "Value"} or type(values["End"]) is not bool:
        raise ValueError("invalid AQWA record fields")
    user_id = "" if values["UserId"] is None else values["UserId"]
    if not isinstance(user_id, str) or not re.fullmatch(r"[A-Za-z0-9]{0,2}", user_id):
        raise ValueError("AQWA user identifier must contain up to two ASCII letters or digits")
    value = values["Value"]
    if type(value) not in (int, float) or value == 0:
        raise ValueError("zero invokes the AQWA default; supply a nonzero SI value")
    number = str(value).upper()
    if len(number) > 10 or not re.fullmatch(r"[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:E[+-]?\d+)?", number):
        raise ValueError("AQWA value must fit the ten-character real field without rounding")
    end = "END" if values["End"] else "   "
    return f" {end}{user_id:<2}{path}{number:>10}\n"
