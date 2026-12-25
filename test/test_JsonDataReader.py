# -*- coding: utf-8 -*-
import json

import pytest

from src.JsonDataReader import JsonDataReader
from src.Types import DataType


def write_json(tmp_path, payload) -> str:
    path = tmp_path / "students.json"
    path.write_text(
        json.dumps(payload, ensure_ascii=False),
        encoding="utf-8",
    )
    return str(path)


class TestJsonDataReader:
    def test_read_valid_file(self, tmp_path) -> None:
        path = write_json(
            tmp_path,
            {
                "Иванов Иван Иванович": {
                    "математика": 80,
                    "литература": 76,
                },
                "Петров Пётр Петрович": {"химия": 61},
            },
        )
        expected: DataType = {
            "Иванов Иван Иванович": [
                ("математика", 80),
                ("литература", 76),
            ],
            "Петров Пётр Петрович": [("химия", 61)],
        }
        assert JsonDataReader().read(path) == expected

    def test_empty_object(self, tmp_path) -> None:
        path = write_json(tmp_path, {})
        assert JsonDataReader().read(path) == {}

    def test_student_without_subjects(self, tmp_path) -> None:
        path = write_json(tmp_path, {"Иванов": {}})
        assert JsonDataReader().read(path) == {"Иванов": []}

    def test_root_must_be_object(self, tmp_path) -> None:
        path = write_json(tmp_path, [{"Иванов": {"химия": 80}}])
        with pytest.raises(ValueError, match="Корень JSON"):
            JsonDataReader().read(path)

    def test_subjects_must_be_object(self, tmp_path) -> None:
        path = write_json(tmp_path, {"Иванов": [["химия", 80]]})
        with pytest.raises(ValueError, match="должны быть объектом"):
            JsonDataReader().read(path)

    @pytest.mark.parametrize("bad_score", ["80", 80.5, True, None])
    def test_score_must_be_integer(self, tmp_path, bad_score) -> None:
        path = write_json(tmp_path, {"Иванов": {"химия": bad_score}})
        with pytest.raises(ValueError, match="целым числом"):
            JsonDataReader().read(path)

    def test_invalid_json(self, tmp_path) -> None:
        path = tmp_path / "broken.json"
        path.write_text("{not valid", encoding="utf-8")
        with pytest.raises(ValueError):
            JsonDataReader().read(str(path))

    def test_missing_file(self, tmp_path) -> None:
        with pytest.raises(FileNotFoundError):
            JsonDataReader().read(str(tmp_path / "missing.json"))
