# -*- coding: utf-8 -*-
from Types import DataType


class DebtCounter:
    """Подсчитывает студентов с хотя бы одной академической задолженностью."""

    PASSING_SCORE = 61

    def __init__(self, data: DataType) -> None:
        self.data: DataType = data

    def calc(self) -> int:
        return sum(
            1
            for subjects in self.data.values()
            if any(score < self.PASSING_SCORE for _, score in subjects)
        )
