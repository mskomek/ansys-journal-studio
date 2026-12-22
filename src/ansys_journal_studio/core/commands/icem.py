"""Serialize a restricted subset of documented ICEM Tcl commands."""

import math
import re


def _full_path(value):
    return isinstance(value, str) and re.fullmatch(r"(?:[A-Za-z]:/|/)[A-Za-z0-9_./-]+", value)


def serialize_icem(path, prompts):
    if not re.fullmatch(r"ic_[a-z][a-z0-9_]*", path):
        raise ValueError("invalid ICEM command")
    prompts = list(prompts)
    while prompts and prompts[-1][1] is None:
        prompts.pop()
    words = [path]
    for parameter, value, repeat in prompts:
        if repeat:
            raise ValueError("repeated ICEM arguments are unsupported")
        kind = parameter["type"]
        if kind == "token" and isinstance(value, str) and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.:-]*", value):
            words.append(value)
        elif kind == "path" and _full_path(value):
            words.append(value)
        elif (kind == "list" and parameter.get("constraints", {}).get("item_type") == "path"
              and isinstance(value, list) and value and all(_full_path(item) for item in value)):
            words.append("{" + " ".join(value) + "}")
        elif kind == "string" and value == "":
            words.append("{}")
        elif (kind == "string" and isinstance(value, str)
              and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.:-]*(?: [A-Za-z_][A-Za-z0-9_.:-]*)*", value)):
            words.append("{" + value + "}" if " " in value else value)
        elif kind == "integer" and type(value) is int:
            words.append(str(value))
        elif kind == "decimal" and (type(value) is int or (type(value) is float and math.isfinite(value))):
            words.append(str(value))
        elif (kind == "vector" and isinstance(value, list) and len(value) in (2, 3)
              and all(type(item) is int or (type(item) is float and math.isfinite(item)) for item in value)):
            words.append("{" + " ".join(map(str, value)) + "}")
        else:
            raise ValueError("unsupported ICEM Tcl argument")
    return " ".join(words) + "\n"
