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

#  pyright: basic

from abc import ABC, abstractmethod
from typing import Any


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

    def _store(self, data: Any) -> None:
        if not self.validate(data):
            raise ValueError(f"Improper {self._data_type} data")
        items: list[Any] = data if isinstance(data, list) else [data]
        self._data.extend(self._item_to_str(item) for item in items)

    def _validate_list(self, data: list[Any]) -> bool:
        return all(self.validate(item) for item in data)


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return True
        if isinstance(data, list):
            return self._validate_list(data)
        return False

    def ingest(self, data: int | float | list[int | float]) -> None:
        self._store(data)

    @property
    def _data_type(self) -> str:
        return "numeric"


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, str):
            return True
        if isinstance(data, list):
            return self._validate_list(data)
        return False

    def ingest(self, data: str) -> None:
        self._store(data)

    @property
    def _data_type(self) -> str:
        return "text"


class LogProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        if isinstance(data, dict):
            return self._is_valid_dict_entry(data)
        if isinstance(data, list):
            return self._validate_list(data)
        return False

    def ingest(self, data: str) -> None:
        self._store(data)

    @property
    def _data_type(self) -> str:
        return "log"

    @staticmethod
    def _is_valid_dict_entry(entry: Any) -> bool:
        if isinstance(entry, dict):
            items: dict[Any, Any] = entry
            return all(
                    isinstance(k, str) and isinstance(v, str)
                    for k, v in items.items()
                    )
        return False

    @staticmethod
    def _item_to_str(item: dict[str, str]) -> str:
        return f"{": ".join(item.values())}"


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
                f"\tTest invalid ingestion of {type(arg).__name__}"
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
            3
         )

    print("\nTesting Text Processor...")
    proc_test(
            TextProcessor(),
            [42],
            ['Hello', 'Nexus', 'World'],
            'Text value {rank}: {item}',
            1
         )

    print("\nTesting Log Processor...")
    proc_test(
            LogProcessor(),
            ['Hello'],
            [
                {'log_level': 'NOTICE', 'log_message': 'Connection to server'},
                {'log_level': 'ERROR', 'log_message': 'Unauthorized access!!'},
            ],
            'Log entry {rank}: {item}',
            2
         )


if __name__ == "__main__":
    main()
