#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    data_stream.py                                     :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/19 03:59:50 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/19 23:57:37 by alkonsta      ########   odam.nl         #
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
    def data_type(self) -> str: ...

    @property
    def total_processed(self) -> int:
        return self._rank + len(self)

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
            raise ValueError(f"Improper {self.data_type} data")
        self._data.extend(self._item_to_str(item) for item in
                          self._to_list(data))

    def __len__(self) -> int:
        return len(self._data)


class NumericProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        return all((isinstance(item, (int, float))
                    and not isinstance(item, bool))
                   for item in self._to_list(data))

    def ingest(self, data: int | float | list[int | float]) -> None:
        self._store(data)

    @property
    def data_type(self) -> str:
        return "numeric"


class TextProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        return all(isinstance(item, str) for item in self._to_list(data))

    def ingest(self, data: str | list[str]) -> None:
        self._store(data)

    @property
    def data_type(self) -> str:
        return "text"


class LogProcessor(DataProcessor):

    def validate(self, data: Any) -> bool:
        return all(self._is_valid_entry(item) for item in self._to_list(data))

    def ingest(self, data: dict[str, str] | list[dict[str, str]]) -> None:
        self._store(data)

    @property
    def data_type(self) -> str:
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


class DataStream:

    def __init__(self) -> None:
        self._procs: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        if any(type(proc) is type(p) for p in self._procs):
            print((f"DataStream error - {proc.__class__.__name__}"
                  " already registered"))
        else:
            self._procs.append(proc)

    def process_stream(self, stream: list[Any]) -> None:
        for element in stream:
            proc = self._find_processor(element)
            if proc is None:
                print("DataStream error - Can't process element in stream:",
                      element)
            else:
                proc.ingest(element)

    def _find_processor(self, data: Any) -> DataProcessor | None:
        for proc in self._procs:
            if proc.validate(data):
                return proc
        return None

    def print_processors_stats(self) -> None:
        print("== DataStream statistics ==")
        if not self._procs:
            print("No processor found, no data")
        for element in self._procs:
            print((f"{element.data_type.capitalize()} Processor: "
                   f"total {element.total_processed} items processed, "
                   f"remaining {len(element)} on processor"))


def main() -> None:
    print(("=== Code Nexus - Data Stream ==="
           "\n\nInitializing Data Stream..."))
    procs = [NumericProcessor(), TextProcessor(), LogProcessor(),
             NumericProcessor()]
    pipeline = DataStream()
    pipeline.print_processors_stats()

    print("\nRegistering Numeric Processor")
    pipeline.register_processor(procs[0])
    data = [
            'Hello world',
            [3.14, -1, 2.71],
            [{'log_level': 'WARNING',
              'log_message': 'Telnet access! Use ssh instead'},
             {'log_level': 'INFO', 'log_message': 'User wil is connected'}],
            42,
            ['Hi', 'five']
            ]
    print("\nSend first batch of data stream:", data)
    pipeline.process_stream(data)
    pipeline.print_processors_stats()

    print("\nRegistering other data processors")
    for proc in procs[1:]:
        pipeline.register_processor(proc)
    print("Send the same batch again")
    pipeline.process_stream(data)
    pipeline.print_processors_stats()

    print(("\nConsume some elements from the data processors: "
           "Numeric 3, Text 2, Log 1"))
    for _ in range(3):
        _ = procs[0].output()
    for _ in range(2):
        _ = procs[1].output()
    _ = procs[2].output()
    pipeline.print_processors_stats()


if __name__ == "__main__":
    main()
