"""Serialize a restricted subset of documented ICEM Tcl commands."""

import math
import re


def serialize_icem(path, prompts):
    if not re.fullmatch(r"ic_[a-z][a-z0-9_]*", path):
        raise ValueError("invalid ICEM command")
    words = [path]
    for parameter, value, repeat in prompts:
        if repeat:
            raise ValueError("repeated ICEM arguments are unsupported")
        kind = parameter["type"]
        if kind == "token" and isinstance(value, str) and re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.:-]*", value):
            words.append(value)
        elif kind == "integer" and type(value) is int:
            words.append(str(value))
        elif (kind == "vector" and isinstance(value, list) and len(value) == 3
              and all(type(item) is int or (type(item) is float and math.isfinite(item)) for item in value)):
            words.append("{" + " ".join(map(str, value)) + "}")
        else:
            raise ValueError("unsupported ICEM Tcl argument")
    return " ".join(words) + "\n"
