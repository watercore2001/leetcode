from __future__ import annotations

import unittest

from id001_two_sum.chaining_hash_table import ChainingHashTable
from id001_two_sum.hash_table import HashTable
from id001_two_sum.python_dict_hash_table import PythonDictHashTable


class HashTableContract(unittest.TestCase):
    hash_table_class: type[HashTable]

    def setUp(self) -> None:
        if self.__class__ is HashTableContract:
            self.skipTest("base contract test class")

    def make_table(self) -> HashTable:
        return self.hash_table_class()

    def test_put_and_get(self) -> None:
        table = self.make_table()

        table.put("one", 1)
        table.put("two", 2)

        self.assertEqual(1, table.get("one"))
        self.assertEqual(2, table["two"])

    def test_overwrite_existing_key(self) -> None:
        table = self.make_table()

        table.put("dup", 1)
        table.put("dup", 2)

        self.assertEqual(1, len(table))
        self.assertEqual(2, table.get("dup"))

    def test_contains_and_length(self) -> None:
        table = self.make_table()

        table.put("a", 10)
        table.put("b", 20)

        self.assertIn("a", table)
        self.assertNotIn("missing", table)
        self.assertEqual(2, len(table))

    def test_get_with_default(self) -> None:
        table = self.make_table()

        self.assertEqual(-1, table.get("missing", -1))

    def test_get_missing_without_default_raises(self) -> None:
        table = self.make_table()

        with self.assertRaises(KeyError):
            table.get("missing")

    def test_delete(self) -> None:
        table = self.make_table()
        table.put("k", 99)

        removed = table.delete("k")

        self.assertEqual(99, removed)
        self.assertNotIn("k", table)
        self.assertEqual(0, len(table))

    def test_delete_missing_raises(self) -> None:
        table = self.make_table()

        with self.assertRaises(KeyError):
            table.delete("missing")

    def test_items_returns_all_pairs(self) -> None:
        table = self.make_table()
        table.put("x", 1)
        table.put("y", 2)

        self.assertEqual({("x", 1), ("y", 2)}, set(table.items()))


class TestPythonDictHashTable(HashTableContract):
    hash_table_class = PythonDictHashTable


class TestChainingHashTable(HashTableContract):
    hash_table_class = ChainingHashTable


if __name__ == "__main__":
    unittest.main()
