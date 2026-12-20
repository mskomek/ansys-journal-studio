"""Serialize the documented subset of CFD-Post command actions."""

import re


def serialize_action(path, prompts):
    if not re.fullmatch(r">[a-z][a-z0-9]*", path):
        raise ValueError("invalid CFD-Post action")
    fields = []
    for parameter, value, repeat in prompts:
        name, kind = parameter["name"], parameter["type"]
        if repeat or not re.fullmatch(r"[a-z][a-z0-9]*", name):
            raise ValueError("invalid CFD-Post argument")
        if kind == "path":
            if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_./:-]+", value):
                raise ValueError("unsupported CFD-Post filename characters")
        elif kind == "integer":
            if type(value) is not int:
                raise ValueError("invalid CFD-Post integer")
        else:
            raise ValueError("unsupported CFD-Post argument type")
        fields.append(f"{name}={value}")
    return path + (" " + ", ".join(fields) if fields else "") + "\n"
