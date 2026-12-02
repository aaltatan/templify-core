"""The filter rules records can be filtered with (pyrecords rules, pyspecification language)."""

from typing import Any, NamedTuple

from pyrecords import rules
from pyspecification import get_expression_json_schema


class FilterRule(NamedTuple):
    """A filter rule: its name, its arguments as `name: type`, and what it checks."""

    name: str
    arguments: list[str]
    description: str


def filter_rules() -> list[FilterRule]:
    """Return every filter rule usable in a filter schema."""
    expressions = get_expression_json_schema(rules.rules)["$defs"]["expression"]["oneOf"]
    found: list[FilterRule] = []

    for expression in expressions:
        if "name" not in expression.get("properties", {}):
            continue  # the all / any wrapper, not a rule

        properties = expression["properties"]
        arguments = properties["kwargs"]["properties"].items()
        found.append(
            FilterRule(
                properties["name"]["const"],
                [f"{name}: {_type_name(schema)}" for name, schema in arguments],
                expression.get("description", ""),
            )
        )

    return found


def _type_name(schema: dict[str, Any]) -> str:
    """Return a short type name for a json schema: `string`, `date`, `list[string]`, ..."""
    if schema.get("type") == "array":
        return f"list[{_type_name(schema.get('items', {}))}]"

    if "anyOf" in schema:
        return " | ".join(dict.fromkeys(_type_name(option) for option in schema["anyOf"]))

    return schema.get("format") or schema.get("type") or "any"
