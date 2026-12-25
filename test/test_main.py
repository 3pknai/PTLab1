# -*- coding: utf-8 -*-
import pytest
from JsonDataReader import JsonDataReader
from TextDataReader import TextDataReader

from src.main import get_path_from_arguments, get_reader, main


@pytest.fixture()
def correct_arguments_string() -> tuple[list[str], str]:
    return ["-p", "/home/user/file.txt"], "/home/user/file.txt"


@pytest.fixture()
def noncorrect_arguments_string() -> list[str]:
    return ["/home/user/file.txt"]


def test_get_path_from_correct_arguments(
        correct_arguments_string: tuple[list[str], str]) -> None:
    path = get_path_from_arguments(correct_arguments_string[0])
    assert path == correct_arguments_string[1]


def test_get_path_from_noncorrect_arguments(
        noncorrect_arguments_string: list[str]) -> None:
    with pytest.raises(SystemExit) as e:
        get_path_from_arguments(noncorrect_arguments_string[0])
    assert e.type == SystemExit


@pytest.mark.parametrize(
    "path, reader_type",
    [
        ("data/data.json", JsonDataReader),
        ("data/DATA.JSON", JsonDataReader),
        ("data/data.txt", TextDataReader),
    ],
)
def test_get_reader(path: str, reader_type) -> None:
    assert isinstance(get_reader(path), reader_type)


def test_get_reader_rejects_unknown_extension() -> None:
    with pytest.raises(ValueError, match="Неподдерживаемый формат"):
        get_reader("data/data.csv")


def test_main_prints_rating_and_debtors(tmp_path, capsys) -> None:
    path = tmp_path / "students.json"
    path.write_text(
        '{"Иванов": {"математика": 60, "химия": 80}}',
        encoding="utf-8",
    )
    main(["-p", str(path)])
    output = capsys.readouterr().out
    assert "Иванов" in output
    assert "Rating:" in output
    assert "Debtors count:  1" in output
