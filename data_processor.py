#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    data_processor.py                                  :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/18 03:34:25 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/18 04:37:10 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

# mypy: allow-any-explicit
# pyright: reportExplicitAny=false
# pyright: reportUnknownVariableType=false

from abc import ABC, abstractmethod
from typing import Any


class DataProcessor(ABC):

    def __init__(self) -> None:
        self._data: Any

    @abstractmethod
    def validate(self, data: Any) -> bool:
        return False

    @abstractmethod
    def ingest(self, data: Any) -> None:
        if self.validate(data):
            self._data = data
        else:
            raise ValueError(f"Invalid Data: {data}")

    def output(self) -> tuple[int, str]:
        return (0, self._data)


class NumbericProcessor(DataProcessor):

    def __init__(self) -> None:
        super().__init__()
        self._data: int | float | list[int | float]

    def validate(self, data: Any) -> bool:
        if isinstance(data, (int, float)) and not isinstance(data, bool):
            return True
        return isinstance(data, list) and all(
                isinstance(x, (int, float)) and not isinstance(x, bool)
                for x in data
                )

    def ingest(self, data: int | float | list[int | float]) -> None:
        super().ingest(data)


# class TextProcessor(DataProcessor):
#     pass
#
#
# class LogProcessor(DataProcessor):
#     pass

def main() -> None:
    proc = NumbericProcessor()
    args: list[bool | int | float | list[int | float]] = [
            True,
            1,
            1.1,
            [1, 1.1],
            [1, False, 1.1]
            ]
    for arg in args:
        try:
            proc.ingest(arg)
            print(proc.output())
        except ValueError as e:
            print(e)


if __name__ == "__main__":
    main()
