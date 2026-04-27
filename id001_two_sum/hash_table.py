from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Generic, Iterator, TypeVar

K = TypeVar("K")
V = TypeVar("V")


class _MissingType:
    pass


MISSING = _MissingType()


class HashTable(ABC, Generic[K, V]):
    @abstractmethod
    def put(self, key: K, value: V) -> None:
        """Insert or overwrite a value."""

    @abstractmethod
    def get(self, key: K, default: V | _MissingType = MISSING) -> V:
        """Return the value for key or raise KeyError when default is not provided."""

    @abstractmethod
    def delete(self, key: K) -> V:
        """Delete key and return the removed value."""

    @abstractmethod
    def __contains__(self, key: object) -> bool:
        """Return whether key exists."""

    @abstractmethod
    def __len__(self) -> int:
        """Return number of entries."""

    @abstractmethod
    def items(self) -> Iterator[tuple[K, V]]:
        """Yield all key-value pairs."""

    def __getitem__(self, key: K) -> V:
        return self.get(key)

    def __setitem__(self, key: K, value: V) -> None:
        self.put(key, value)

    def __delitem__(self, key: K) -> None:
        self.delete(key)
