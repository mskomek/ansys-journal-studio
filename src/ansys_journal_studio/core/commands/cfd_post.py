"""Serialize the documented subset of CFD-Post command actions."""

import re


def serialize_action(path, prompts, style="keyword"):
    if not re.fullmatch(r">[a-z][a-z0-9]*(?: [a-z][a-z0-9]*)*", path):
        raise ValueError("invalid CFD-Post action")
    if style == "positional":
        if path in (">turbo init", ">turbo more vars") and not prompts:
            return path + "\n"
        if path == ">chart" and len(prompts) == 1:
            parameter, value, repeat = prompts[0]
            if (parameter["name"] != "objectname" or parameter["type"] != "token" or repeat
                    or not isinstance(value, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", value)):
                raise ValueError("unsupported CFD-Post chart name")
            return f"{path} {value}\n"
        if path == ">delete" and len(prompts) == 1:
            parameter, value, repeat = prompts[0]
            if (parameter["name"] != "objectnamelist" or parameter["type"] != "list" or repeat
                    or not isinstance(value, list) or not value
                    or not all(isinstance(item, str)
                               and re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", item) for item in value)):
                raise ValueError("unsupported CFD-Post object list")
            return f"{path} {', '.join(value)}\n"
        if path != ">print" or len(prompts) > 1:
            raise ValueError("unsupported CFD-Post positional action")
        if not prompts:
            return path + "\n"
        parameter, value, repeat = prompts[0]
        if (parameter["name"] != "filename" or parameter["type"] != "path" or repeat
                or not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_./:-]+", value)):
            raise ValueError("unsupported CFD-Post filename")
        return f"{path} {value}\n"
    if style != "keyword":
        raise ValueError("unsupported CFD-Post action style")
    names = {parameter["name"] for parameter, _value, _repeat in prompts}
    if path == ">readstate" and "load" in names and "filename" not in names:
        raise ValueError("CFD-Post readstate load requires a filename")
    fields = []
    for parameter, value, repeat in prompts:
        name, kind = parameter["name"], parameter["type"]
        if repeat or not re.fullmatch(r"[a-z][a-z0-9]*(?: [a-z][a-z0-9]*)*", name):
            raise ValueError("invalid CFD-Post argument")
        if kind == "path":
            if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z0-9_./:-]+", value):
                raise ValueError("unsupported CFD-Post filename characters")
        elif kind == "integer":
            if type(value) is not int:
                raise ValueError("invalid CFD-Post integer")
        elif kind == "boolean":
            if type(value) is not bool:
                raise ValueError("invalid CFD-Post boolean")
            value = "true" if value else "false"
        elif kind == "enum":
            if not isinstance(value, str) or value not in parameter.get("choices", []):
                raise ValueError("invalid CFD-Post option")
        elif kind == "string":
            if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_./:-]*", value):
                raise ValueError("unsupported CFD-Post string token")
        else:
            raise ValueError("unsupported CFD-Post argument type")
        fields.append(f"{name}={value}")
    return path + (" " + ", ".join(fields) if fields else "") + "\n"
