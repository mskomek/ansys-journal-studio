"""Conservative serializers for explicitly described command syntax."""

import json
import keyword
import re

from .aqwa import serialize_glob_record
from .cfd_post import serialize_action
from .icem import serialize_icem
from .mapdl_components import validate_component_selection
from .turbo_grid import serialize_turbo_grid


def _quoted(value):
    if not isinstance(value, str) or any(ord(char) < 32 or char in '"\\' for char in value):
        raise ValueError("quoted value contains unsupported characters")
    return '"' + value + '"'


def _token(value):
    if not isinstance(value, str) or not re.fullmatch(r"[A-Za-z][A-Za-z0-9_.*:/+-]*", value):
        raise ValueError("invalid token")
    return value


def tui_value(kind, value):
    if kind in {"integer", "decimal"}:
        return str(value)
    if kind == "boolean":
        return "yes" if value else "no"
    if kind in {"string", "path"}:
        return _quoted(value)
    if kind in {"token", "enum"}:
        return _token(value) if isinstance(value, str) else str(value)
    raise ValueError(f"unsupported TUI value type: {kind}")


def apdl_value(kind, value):
    if kind in {"integer", "decimal"}:
        return str(value)
    if kind in {"token", "enum"}:
        if value in ("2D", "3D"):
            return value
        return _token(value) if isinstance(value, str) else str(value)
    raise ValueError(f"unsupported APDL field type: {kind}")


def _apdl_file_text(name, value):
    limits = {"Fname": 248, "Ext": 8}
    if name not in limits or not isinstance(value, str):
        raise ValueError("unsupported MAPDL file field")
    if len(value) > limits[name]:
        raise ValueError(f"MAPDL {name} exceeds {limits[name]} characters")
    if not value.isascii() or any(ord(char) < 32 or ord(char) == 127 for char in value):
        raise ValueError(f"MAPDL {name} contains unsupported characters")
    if any(char in value for char in ",!$%\"'*?"):
        raise ValueError(f"MAPDL {name} contains an unsafe delimiter or quote")
    if name == "Ext" and any(char in value for char in "/\\:"):
        raise ValueError("MAPDL Ext cannot contain a path separator")
    if any(char.isspace() for char in value):
        return "'" + value + "'"
    return value


def _apdl_parameter_value(command_path, parameter, value, has_evidence):
    name = parameter["name"]
    if command_path in {"SAVE", "RESUME"} and name in {"Fname", "Ext"}:
        if parameter.get("type") != "string" or not has_evidence(f"parameters.{name}.type"):
            raise ValueError(f"MAPDL {command_path} {name} syntax is not documented")
        return _apdl_file_text(name, value)
    return apdl_value(parameter["type"], value)


def _apdl_title(value):
    if (not isinstance(value, str) or len(value) > 72 or not value.isascii()
            or any(char in value for char in ",!$%\r\n\"'")):
        raise ValueError("MAPDL title must be a single safe line of at most 72 characters")
    return value


def python_value(kind, value):
    if kind == "reference":
        from .values import validate_value

        problem = validate_value({"type": kind}, value)
        if problem:
            raise ValueError(problem)
        return value
    if kind in {"integer", "decimal", "boolean", "string", "path", "token", "enum"}:
        return repr(value)
    raise ValueError(f"unsupported Python argument type: {kind}")


def _python_parameter_value(parameter, value):
    if parameter["type"] == "list" and parameter.get("constraints", {}).get("item_type") == "reference":
        return "[" + ", ".join(python_value("reference", item) for item in value) + "]"
    return python_value(parameter["type"], value)


def _python_callable(path):
    for part in path.split("."):
        match = re.fullmatch(r"([^\[\]]+)(?:\[(0|[1-9][0-9]*)\])?", part)
        if not match or not match[1].isidentifier() or keyword.iskeyword(match[1]):
            return False
    return True


def _system_coupling_value(parameter, value):
    if parameter["type"] == "list":
        kind = parameter.get("constraints", {}).get("item_type")
        if kind not in ("integer", "decimal", "boolean", "string", "path", "token"):
            raise ValueError("System Coupling list item type is unknown")
        return "[" + ", ".join(python_value(kind, item) for item in value) + "]"
    return python_value(parameter["type"], value)


def scheme_value(kind, value):
    if kind in {"integer", "decimal"}:
        return str(value)
    if kind == "boolean":
        return "#t" if value else "#f"
    if kind in {"string", "path"}:
        return json.dumps(value, ensure_ascii=False)
    if kind in {"token", "enum"} and isinstance(value, str):
        return _token(value)
    raise ValueError(f"unsupported Scheme argument type: {kind}")


def serialize(language, path, prompts, extensions, has_evidence):
    if language == "turbo-grid-ccl":
        style = extensions.get("call_style")
        if style not in ("keyword", "positional") or not has_evidence("extensions.call_style"):
            raise ValueError("TurboGrid action syntax is not documented")
        return serialize_turbo_grid(path, prompts, style)
    if language == "icem-tcl":
        if extensions.get("call_style") != "positional" or not has_evidence("extensions.call_style"):
            raise ValueError("ICEM Tcl syntax is not documented")
        return serialize_icem(path, prompts)
    if language == "aqwa-record":
        return serialize_glob_record(path, prompts, extensions, has_evidence)
    if language == "cfd-post":
        style = extensions.get("call_style")
        if style not in ("keyword", "positional") or not has_evidence("extensions.call_style"):
            raise ValueError("CFD-Post action syntax is not documented")
        return serialize_action(path, prompts, style)
    if language == "tui":
        standalone = {"switch-to-solution-mode", "cd", "!cd", "?"}
        if (not re.fullmatch(r"/[A-Za-z0-9_-]+(?:/[A-Za-z0-9_-]+)*\??", path)
                and path not in standalone):
            raise ValueError("invalid executable TUI path")
        if path in standalone and prompts:
            raise ValueError("documented standalone TUI command takes no arguments")
        fields = []
        for parameter, value, repeat in prompts:
            if repeat:
                if (not isinstance(value, list) or extensions.get("tui_list_terminator") != "()"
                        or not has_evidence("extensions.tui_list_terminator")):
                    raise ValueError("list termination is not documented")
                kind = parameter.get("constraints", {}).get("item_type")
                if kind not in ("integer", "decimal", "boolean", "string", "path", "token"):
                    raise ValueError("list item type is unknown")
                from .values import validate_value

                for item in value:
                    problem = validate_value({"type": kind}, item)
                    if problem:
                        raise ValueError(problem)
                    fields.append(tui_value(kind, item))
                fields.append("()")
            else:
                fields.append(tui_value(parameter["type"], value))
        return " ".join([path, *fields]) + "\n"
    if any(repeat for _, _, repeat in prompts):
        raise ValueError("repeat prompts are unsupported for this language")
    if language == "apdl":
        if not re.fullmatch(r"(?:[/*]?[A-Za-z][A-Za-z0-9]*)", path):
            raise ValueError("invalid APDL command")
        validate_component_selection(path, prompts, extensions, has_evidence)
        fields = [
            "" if value is None or value == "" else
            _apdl_title(value) if path == "/TITLE" and parameter["name"] == "Title"
            and parameter["type"] == "string" else
            _apdl_parameter_value(path, parameter, value, has_evidence)
            for parameter, value, _ in prompts
        ]
        while fields and not fields[-1]:
            fields.pop()
        return ",".join([path, *fields]) + "\n"
    if language == "python":
        if not _python_callable(path):
            raise ValueError("invalid Python callable")
        if extensions.get("call_style") == "keyword":
            fields = []
            for parameter, value, _ in prompts:
                name = parameter["name"]
                if not name.isidentifier() or keyword.iskeyword(name):
                    raise ValueError("invalid Python argument name")
                fields.append(f"{name}={_python_parameter_value(parameter, value)}")
            return f"{path}({', '.join(fields)})\n"
        fields = [_python_parameter_value(p, v) for p, v, _ in prompts]
        return f"{path}({', '.join(fields)})\n"
    if language == "system-coupling":
        if not path.isidentifier() or keyword.iskeyword(path):
            raise ValueError("invalid System Coupling command")
        fields = []
        for parameter, value, _ in prompts:
            name = parameter["name"]
            if not name.isidentifier() or keyword.iskeyword(name):
                raise ValueError("invalid System Coupling argument")
            fields.append(f"{name}={_system_coupling_value(parameter, value)}")
        return f"{path}({', '.join(fields)})\n"
    if language == "scheme":
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_*-]*", path):
            raise ValueError("invalid Scheme symbol")
        fields = [scheme_value(p["type"], v) for p, v, _ in prompts]
        return "(" + " ".join([path, *fields]) + ")\n"
    raise ValueError("unsupported command language")
