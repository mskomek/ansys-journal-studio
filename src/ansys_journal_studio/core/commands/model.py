"""Serializable version-two command contracts."""

from typing import Any, Literal, TypedDict

CommandKind = Literal["executable", "menu", "alias", "unknown"]
DefaultKind = Literal["literal", "runtime", "context", "suggested", "required", "unknown", "none"]
ParameterType = Literal["integer", "decimal", "enum", "boolean", "token", "string", "path",
                        "list", "vector", "expression"]
Verification = Literal["unknown", "documented", "runtime"]


class DefaultValue(TypedDict, total=False):
    kind: DefaultKind
    value: Any


class Parameter(TypedDict, total=False):
    name: str
    type: ParameterType
    required: bool
    default: DefaultValue
    units: str
    choices: list[Any]
    constraints: dict[str, Any]
    source_ids: list[str]


class Prompt(TypedDict, total=False):
    id: str
    parameter: str
    next: str
    branches: dict[str, str]
    repeat: bool


class Command(TypedDict, total=False):
    command_id: str
    product_id: str
    version_id: str
    mode_scope: str
    language: str
    command_path: str
    kind: CommandKind
    parameter_status: Literal["unknown", "partial", "complete"]
    parameters: list[Parameter]
    prompts: list[Prompt]
    prompt_start: str
    workflows: list[str]
    sources: list[dict[str, Any]]
    field_evidence: list[dict[str, Any]]
    dependencies: list[str]
    preconditions: list[str]
    headless_compatibility: str
    verification_status: Verification
    extensions: dict[str, Any]
    legacy: dict[str, Any]
