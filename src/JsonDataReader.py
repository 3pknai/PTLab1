# -*- coding: utf-8 -*-
import json

from DataReader import DataReader
from Types import DataType


class JsonDataReader(DataReader):
    """Читает успеваемость из JSON-объекта вида "студент - предметы"."""

    def read(self, path: str) -> DataType:
        with open(path, encoding="utf-8") as file:
            raw = json.load(file)

        if not isinstance(raw, dict):
            raise ValueError("Корень JSON должен быть объектом")

        students: DataType = {}
        for name, subjects in raw.items():
            if not isinstance(subjects, dict):
                raise ValueError(
                    f'Предметы студента "{name}" должны быть объектом'
                )
            pairs: list[tuple[str, int]] = []
            for subject, score in subjects.items():
                if not isinstance(score, int) or isinstance(score, bool):
                    raise ValueError(
                        f'Балл по предмету "{subject}" у' + \
                        f'студента "{name}" должен быть целым числом'
                    )
                pairs.append((subject, score))
            students[name] = pairs
        return students
