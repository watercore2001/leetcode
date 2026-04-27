from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator

from .hash_table import HashTable, MISSING, K, V, _MissingType


@dataclass
class ChainNode:
    key: K
    value: V
    next: ChainNode | None = None


class ChainingHashTable(HashTable[K, V]):
    def __init__(
        self,
        initial_capacity: int = 8,
        load_factor: float = 0.75,
    ) -> None:
        if initial_capacity <= 0:
            raise ValueError("initial_capacity must be positive")
        if load_factor <= 0:
            raise ValueError("load_factor must be positive")

        self._bucket_count = initial_capacity
        self._load_factor = load_factor
        self._size = 0
        self._buckets: list[ChainNode | None] = [None] * self._bucket_count

    def put(self, key: K, value: V) -> None:
        if self._should_resize():
            self._resize()

        bucket_index = self._bucket_index(key)
        current = self._buckets[bucket_index]

        while current is not None:
            if current.key == key:
                current.value = value
                return
            current = current.next

        self._buckets[bucket_index] = ChainNode(
            key=key,
            value=value,
            next=self._buckets[bucket_index],
        )
        self._size += 1

    def get(self, key: K, default: V | _MissingType = MISSING) -> V:
        node = self._find_node(key)
        if node is not None:
            return node.value
        if default is not MISSING:
            return default
        raise KeyError(key)

    def delete(self, key: K) -> V:
        bucket_index = self._bucket_index(key)
        current = self._buckets[bucket_index]
        previous: ChainNode | None = None

        while current is not None:
            if current.key == key:
                if previous is None:
                    self._buckets[bucket_index] = current.next
                else:
                    previous.next = current.next
                self._size -= 1
                return current.value
            previous = current
            current = current.next

        raise KeyError(key)

    def __contains__(self, key: object) -> bool:
        return self._find_node(key) is not None

    def __len__(self) -> int:
        return self._size

    def items(self) -> Iterator[tuple[K, V]]:
        for bucket in self._buckets:
            current = bucket
            while current is not None:
                yield current.key, current.value
                current = current.next

    def _bucket_index(self, key: object) -> int:
        return hash(key) % self._bucket_count

    def _find_node(self, key: object) -> ChainNode | None:
        bucket_index = self._bucket_index(key)
        current = self._buckets[bucket_index]
        while current is not None:
            if current.key == key:
                return current
            current = current.next
        return None

    def _should_resize(self) -> bool:
        return self._size / self._bucket_count >= self._load_factor

    def _resize(self) -> None:
        old_buckets = self._buckets
        self._bucket_count *= 2
        self._buckets = [None] * self._bucket_count

        for bucket in old_buckets:
            current = bucket
            while current is not None:
                # 先把 next node 拿出来，因为要修改 current object 了
                next_node = current.next

                # 由于不存在重复 key 的问题，所以可以直接用这三行来加 object
                # 重复 key 的问题应该是在 put 中考虑
                new_index = self._bucket_index(current.key)
                current.next = self._buckets[new_index]
                self._buckets[new_index] = current

                # 开始遍历下一个
                current = next_node
