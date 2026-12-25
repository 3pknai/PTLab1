# -*- coding: utf-8 -*-
import argparse
import sys
from pathlib import Path

from CalcRating import CalcRating
from DataReader import DataReader
from DebtCounter import DebtCounter
from JsonDataReader import JsonDataReader
from TextDataReader import TextDataReader


def get_path_from_arguments(args: list[str]) -> str:
    parser = argparse.ArgumentParser(description="Path to datafile")
    parser.add_argument(
        "-p",
        dest="path",
        type=str,
        required=True,
        help="Path to datafile",
    )
    parsed = parser.parse_args(args)
    return parsed.path


def get_reader(path: str) -> DataReader:
    suffix = Path(path).suffix.lower()
    if suffix == ".json":
        return JsonDataReader()
    if suffix == ".txt":
        return TextDataReader()
    raise ValueError(f"Неподдерживаемый формат файла: {suffix or '<нет>'}")


def main(args: list[str] | None = None) -> None:
    arguments = sys.argv[1:] if args is None else args
    path = get_path_from_arguments(arguments)
    students = get_reader(path).read(path)
    print("Students: ", students)
    print("Rating: ", CalcRating(students).calc())
    print("Debtors count: ", DebtCounter(students).calc())


if __name__ == "__main__":
    main()
