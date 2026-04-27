from __future__ import annotations

from typing import Iterator

from .hash_table import HashTable, MISSING, K, V, _MissingType


class PythonDictHashTable(HashTable[K, V]):
    def __init__(self) -> None:
        self._data: dict[K, V] = {}

    def put(self, key: K, value: V) -> None:
        self._data[key] = value

    def get(self, key: K, default: V | _MissingType = MISSING) -> V:
        if default is MISSING:
            return self._data[key]
        return self._data.get(key, default)

    def delete(self, key: K) -> V:
        return self._data.pop(key)

    def __contains__(self, key: object) -> bool:
        return key in self._data

    def __len__(self) -> int:
        return len(self._data)

    def items(self) -> Iterator[tuple[K, V]]:
        return iter(self._data.items())
