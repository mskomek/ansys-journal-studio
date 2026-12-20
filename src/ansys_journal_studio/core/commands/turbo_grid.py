"""Serialize documented TurboGrid session actions using restricted values."""

import re


def serialize_turbo_grid(path, prompts):
    allowed = {">mesh": (), ">saveblade": ("filename",), ">tetin": ("filename",),
               ">savemesh": ("filename", "solver")}
    if path not in allowed or tuple(p["name"] for p, _v, _r in prompts) != allowed[path]:
        raise ValueError("unsupported TurboGrid action arguments")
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
        else:
            raise ValueError("unsupported TurboGrid argument")
        fields.append(f"{name}={value}")
    return path + (" " + ", ".join(fields) if fields else "") + "\n"
