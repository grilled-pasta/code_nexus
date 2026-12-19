#!/usr/bin/env python
# *************************************************************************** #
#                                                                             #
#                                                         ::::::::            #
#    data_pipeline.py                                   :+:    :+:            #
#                                                      +:+                    #
#    By: alkonsta <alkonsta@student.codam.nl>         +#+                     #
#                                                    +#+                      #
#    Created: 2026/12/19 03:59:50 by alkonsta      #+#    #+#                 #
#    Updated: 2026/12/19 23:57:37 by alkonsta      ########   odam.nl         #
#                                                                             #
# *************************************************************************** #

import typing
from data_processor import DataProcessor


def __len__(self: DataProcessor) -> int:
    return len(self._data)


class DataStream:

    def __init__(self) -> None:
        self._procs: list[DataProcessor] = []

    def register_processor(self, proc: DataProcessor) -> None:
        if proc in self._procs:
            raise ValueError(
                f"{proc.__class__.__name__} processor already registered")
        self._procs.append(proc)

    def process_stream(self, stream: list[typing.Any]) -> None:
        for element in stream:
            ingested = False
            for proc in self._procs:
                if proc.validate(element):
                    proc.ingest(element)
                    ingested = True
            if not ingested:
                raise ValueError(f"Can't process element in stream: {element}")

    def print_processor_stats(self) -> None:
        print("== DataStream statistics ==")
        for element in self._procs:
            print()
        else:
            print("No processor found, no data")


def main() -> None:
    setattr(DataProcessor, "__len__", __len__)
    print((
        "=== Code Nexus - Data Stream ===\n"
        "Initializing Data Streams..."
        ))
    setattr(DataProcessor, "__len__", __len__)


if __name__ == "__main__":
    main()
