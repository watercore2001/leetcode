from __future__ import annotations

from dataclasses import dataclass
from typing import Iterator

from .hash_table import HashTable, MISSING, K, V, _MissingType


class _DeletedSlot:
    pass


DELETED = _DeletedSlot()


@dataclass
class Entry:
    key: K
    value: V


class OpenAddressingHashTable(HashTable[K, V]):
    def __init__(
        self,
        initial_capacity: int = 8,
        load_factor: float = 0.75,
    ) -> None:
        if initial_capacity <= 0:
            raise ValueError("initial_capacity must be positive")
        if load_factor <= 0:
            raise ValueError("load_factor must be positive")

        self._capacity = initial_capacity
        self._load_factor = load_factor
        self._size = 0
        self._deleted_count = 0
        self._slots: list[Entry | _DeletedSlot | None] = [None] * self._capacity

    def put(self, key: K, value: V) -> None:
        if self._should_resize():
            self._resize()

        # TODO: 实现开放寻址插入。
        # 建议先决定探测策略，例如线性探测:
        #   index, index + 1, index + 2, ...
        # 需要处理三种情况:
        # - 命中相同 key: 覆盖 value
        # - 命中 DELETED: 记住第一个墓碑位置，继续探测
        # - 命中 None: 在第一个墓碑或当前空槽写入新 Entry，并更新 size
        raise NotImplementedError("implement open addressing put")

    def get(self, key: K, default: V | _MissingType = MISSING) -> V:
        index = self._find_slot_index(key)
        if index is not None:
            entry = self._slots[index]
            assert isinstance(entry, Entry)
            return entry.value
        if default is not MISSING:
            return default
        raise KeyError(key)

    def delete(self, key: K) -> V:
        # TODO: 找到 key 所在槽位后，将其标记成 DELETED。
        # - 返回被删除的 value
        # - self._size -= 1
        # - self._deleted_count += 1
        # - 不存在则 raise KeyError(key)
        raise NotImplementedError("implement open addressing delete")

    def __contains__(self, key: object) -> bool:
        return self._find_slot_index(key) is not None

    def __len__(self) -> int:
        return self._size

    def items(self) -> Iterator[tuple[K, V]]:
        for slot in self._slots:
            if isinstance(slot, Entry):
                yield slot.key, slot.value

    def _find_slot_index(self, key: object) -> int | None:
        # TODO: 沿着探测序列查找 key。
        # - 遇到 Entry 且 key 相等: 返回槽位下标
        # - 遇到 DELETED: 继续
        # - 遇到 None: 可以停止，说明不存在
        raise NotImplementedError("implement open addressing lookup")

    def _probe(self, key: object) -> Iterator[int]:
        start = hash(key) % self._capacity
        for offset in range(self._capacity):
            yield (start + offset) % self._capacity

    def _should_resize(self) -> bool:
        used = self._size + self._deleted_count
        return used / self._capacity >= self._load_factor

    def _resize(self) -> None:
        # TODO: 扩容后重建整个表。
        # 一般做法:
        # - capacity 翻倍
        # - 重置 slots / size / deleted_count
        # - 把旧表里所有 Entry 重新插入新表
        raise NotImplementedError("implement open addressing resize")
