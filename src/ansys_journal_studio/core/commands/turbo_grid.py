"""Serialize documented TurboGrid session actions using restricted values."""

import re


def serialize_turbo_grid(path, prompts):
    allowed = {">mesh": (), ">saveblade": ("filename",), ">tetin": ("filename",),
               ">savemesh": ("filename", "solver"), ">readsession": ("filename",),
               ">savestate": ("mode", "filename")}
    names = tuple(p["name"] for p, _v, _r in prompts)
    if path not in allowed or names != tuple(name for name in allowed[path] if name in names):
        raise ValueError("unsupported TurboGrid action arguments")
    if path in (">saveblade", ">tetin", ">savemesh") and names != allowed[path]:
        raise ValueError("required TurboGrid arguments are missing")
    fields = []
    for parameter, value, repeat in prompts:
        name = parameter["name"]
        if repeat:
            raise ValueError("repeated TurboGrid arguments are unsupported")
        if name == "filename" and parameter["type"] == "path" and isinstance(value, str):
            if not re.fullmatch(r"[A-Za-z0-9_./:-]+", value):
                raise ValueError("unsupported TurboGrid filename")
        elif name == "solver" and parameter["type"] == "enum" and value in ("cfx5", "tascflow"):
            pass
        elif name == "mode" and parameter["type"] == "enum" and value in ("none", "overwrite"):
            pass
        else:
            raise ValueError("unsupported TurboGrid argument")
        fields.append(f"{name}={value}")
    return path + (" " + ", ".join(fields) if fields else "") + "\n"
