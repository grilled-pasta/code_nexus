#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    data_processor.py                                  :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/18 03:34:25 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/19 21:44:04 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

# pyright: reportExplicitAny=false

from abc import ABC, abstractmethod
from typing import Any, TypeGuard


class DataProcessor(ABC):

    def __init__(self) -> None:
        self._data: list[str] = []
        self._rank: int = 0

    @abstractmethod
    def validate(self, data: Any) -> bool: ...

    @abstractmethod
    def ingest(self, data: Any) -> None: ...

    @property
    @abstractmethod
    def _data_type(self) -> str: ...

    def output(self) -> tuple[int, str]:
        item = self._data.pop(0)
        self._rank += 1
        return self._rank - 1, item

    @staticmethod
    def _item_to_str(item: Any) -> str:
        return str(item)

    @staticmethod
    def _to_list(data: Any) -> list[Any]:
        return data if DataProcessor._is_list(data) else [data]

    @staticmethod
    def _is_list(data: Any) -> TypeGuard[list[Any]]:
        return isinstance(data, list)

    def _store(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError(f"Improper {self._data_type} data")
        self._data.extend(self._item_to_str(item) for item in
                          self._to_list(data))


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        return all((isinstance(item, (int, float))
                    and not isinstance(item, bool))
                   for item in self._to_list(data))

    def ingest(self, data: int | float | list[int | float]) -> None:
        self._store(data)

    @property
    def _data_type(self) -> str:
        return "numeric"


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        return all(isinstance(item, str) for item in self._to_list(data))

    def ingest(self, data: str | list[str]) -> None:
        self._store(data)

    @property
    def _data_type(self) -> str:
        return "text"


class LogProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        return all(self._is_valid_entry(item) for item in self._to_list(data))

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        self._store(data)

    @property
    def _data_type(self) -> str:
        return "log"

    @staticmethod
    def _is_valid_entry(data: Any) -> TypeGuard[dict[str, str]]:
        return (LogProcessor._is_dict(data) and all(
            isinstance(k, str) and isinstance(v, str)
            for k, v in data.items()))

    @staticmethod
    def _is_dict(data: Any) -> TypeGuard[dict[Any, Any]]:
        return isinstance(data, dict)

    @staticmethod
    def _item_to_str(item: dict[str, str]) -> str:
        return ": ".join(item.values())


def proc_test(proc: DataProcessor, validate: list[Any], data: list[Any],
              template: str, count: int) -> None:
    for arg in validate:
        print(f"\tTrying to validate input {arg!r}: {proc.validate(arg)}")
    accepted: list[Any] = []
    for arg in data:
        try:
            proc.ingest(arg)
        except ValueError as e:
            print((
                f"\tTest invalid ingestion of "
                f"{"string" if type(arg) is str else type(arg).__name__}"
                f" {arg!r} without prior validation:"
                f"\n\tGot exception: {e}"
                ))
        else:
            accepted.append(arg)
    print((
        f"\tProcessing data: {accepted}"
        f"\n\tExtracting {count} value{'s' if count != 1 else ''}..."
        ))
    for _ in range(count):
        rank, item = proc.output()
        print(f"\t{template.format(rank=rank, item=item)}")


def main() -> None:
    print("=== Code Nexus - Data Processor ===")

    print("\nTesting Numeric Processor...")
    proc_test(
            NumericProcessor(),
            [42, 'Hello'],
            ['foo', 1, 2, 3, 4, 5],
            'Numeric value {rank}: {item}',
            3)

    print("\nTesting Text Processor...")
    proc_test(
            TextProcessor(),
            [42],
            ['Hello', 'Nexus', 'World'],
            'Text value {rank}: {item}',
            1)

    print("\nTesting Log Processor...")
    proc_test(
            LogProcessor(),
            ['Hello'],
            [
                {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
                {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'},
            ],
            'Log entry {rank}: {item}',
            2)


if __name__ == "__main__":
    main()
