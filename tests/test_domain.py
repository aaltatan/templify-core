from datetime import datetime

import pytest

from templify.filters import filter_rules
from templify.stores import InvalidRecordsError, records_from_rows

SCHEMA = {
    "type": "object",
    "properties": {"name": {"type": "string"}, "born": {"type": "string", "format": "date"}},
    "required": ["name"],
}


def test_records_from_rows_drops_unknown_and_empty_and_dates_to_iso() -> None:
    rows = [{"name": "Rama", "born": datetime(2000, 1, 2), "extra": 1, "x": None}]  # noqa: DTZ001

    assert records_from_rows(SCHEMA, rows) == [{"name": "Rama", "born": "2000-01-02"}]


def test_records_from_rows_reports_every_bad_row() -> None:
    with pytest.raises(InvalidRecordsError) as error:
        records_from_rows(SCHEMA, [{"name": "ok"}, {"name": None}, {"born": "nope"}])

    assert [e.split(":")[0] for e in error.value.errors] == ["Row 2", "Row 3"]


def test_filter_rules_have_names_and_typed_arguments() -> None:
    rules = {rule.name: rule for rule in filter_rules()}

    assert "is_null" in rules
    assert all(": " in argument for rule in rules.values() for argument in rule.arguments)
