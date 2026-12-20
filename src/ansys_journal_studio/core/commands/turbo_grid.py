"""Serialize documented TurboGrid session actions using restricted values."""

import re


def serialize_turbo_grid(path, prompts, style="keyword"):
    if style == "positional":
        if path == ">print" and not prompts:
            return path + "\n"
        if len(prompts) != 1 or path not in (">print", ">chart", ">delete"):
            raise ValueError("unsupported TurboGrid positional action")
        parameter, value, repeat = prompts[0]
        if repeat:
            raise ValueError("repeated TurboGrid arguments are unsupported")
        if (path == ">print" and parameter["name"] == "filename" and parameter["type"] == "path"
                and isinstance(value, str) and re.fullmatch(r"[A-Za-z0-9_./:-]+", value)):
            return f"{path} {value}\n"
        if (path == ">chart" and parameter["name"] == "objectname" and parameter["type"] == "token"
                and isinstance(value, str) and re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", value)):
            return f"{path} {value}\n"
        if (path == ">delete" and parameter["name"] == "objectnamelist" and parameter["type"] == "list"
                and isinstance(value, list) and value and all(
                    isinstance(item, str) and re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", item) for item in value
                )):
            return f"{path} {', '.join(value)}\n"
        raise ValueError("unsupported TurboGrid positional argument")
    if style != "keyword":
        raise ValueError("unsupported TurboGrid action style")
    allowed = {">mesh": (), ">saveblade": ("filename",), ">tetin": ("filename",),
               ">savemesh": ("filename", "solver"), ">readsession": ("filename",),
               ">savestate": ("mode", "filename"), ">session stop": ()}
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
