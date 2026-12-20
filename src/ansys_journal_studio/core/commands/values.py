"""Validate supplied command values without evaluating expressions."""

import keyword

from .validation import _value_matches


def validate_value(parameter: dict, value) -> str | None:
    kind = parameter["type"]
    if kind == "expression":
        return "expression rendering is unsupported"
    if not _value_matches(kind, value):
        return f"expected {kind}"
    if kind == "reference" and (
        not value.isascii() or not value.isidentifier() or keyword.iskeyword(value)
    ):
        return "expected a Python variable name"
    if kind == "enum" and not any(
        type(value) is type(choice) and value == choice for choice in parameter["choices"]
    ):
        return "value is outside the choices"
    limits = parameter.get("constraints", {})
    if kind in {"integer", "decimal"}:
        if "min" in limits and value < limits["min"]:
            return "value is below minimum"
        if "max" in limits and value > limits["max"]:
            return "value is above maximum"
    if kind == "integer" and "integer_ranges" in limits and not any(
        value >= low and (high is None or value <= high)
        for low, high in limits["integer_ranges"]
    ):
        return "value is outside the documented ranges"
    if kind in {"string", "path", "token", "list", "vector"}:
        if "min_length" in limits and len(value) < limits["min_length"]:
            return "value is too short"
        if "max_length" in limits and len(value) > limits["max_length"]:
            return "value is too long"
    if kind in {"list", "vector"} and "item_type" in limits:
        for item in value:
            problem = validate_value({"type": limits["item_type"]}, item)
            if problem:
                return f"invalid list item: {problem}"
    return None
