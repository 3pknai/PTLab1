# -*- coding: utf-8 -*-
import pytest

from src.DebtCounter import DebtCounter
from src.Types import DataType


@pytest.mark.parametrize(
    "data, expected",
    [
        ({}, 0),
        ({"Иванов": [("математика", 61), ("химия", 100)]}, 0),
        ({"Иванов": [("математика", 60)]}, 1),
        (
            {
                "Иванов": [("математика", 60), ("химия", 40)],
                "Петров": [("математика", 61), ("химия", 90)],
                "Сидоров": [("математика", 100), ("химия", 59)],
            },
            2,
        ),
        ({"Иванов": []}, 0),
        ({"Иванов": [("математика", 0)]}, 1),
    ],
)
def test_calc(data: DataType, expected: int) -> None:
    assert DebtCounter(data).calc() == expected


def test_data_is_not_modified() -> None:
    data: DataType = {"Иванов": [("математика", 60)]}
    before = {"Иванов": [("математика", 60)]}
    DebtCounter(data).calc()
    assert data == before
