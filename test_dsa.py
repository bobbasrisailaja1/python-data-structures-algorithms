"""Unit tests for data_structures.py and algorithms.py.

Run with:  python3 -m unittest test_dsa -v
"""

import unittest

from algorithms import bfs, binary_search, dfs, fibonacci, merge_sort, quick_sort
from data_structures import BinarySearchTree, HashMap, LinkedList, Queue, Stack


class TestStack(unittest.TestCase):
    def test_push_pop_peek(self):
        stack = Stack()
        self.assertTrue(stack.is_empty())
        stack.push(1)
        stack.push(2)
        self.assertEqual(stack.peek(), 2)
        self.assertEqual(stack.pop(), 2)  # LIFO: last in, first out
        self.assertEqual(stack.pop(), 1)
        self.assertTrue(stack.is_empty())

    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError):
            Stack().pop()


class TestQueue(unittest.TestCase):
    def test_enqueue_dequeue(self):
        queue = Queue()
        queue.enqueue("ticket-1")
        queue.enqueue("ticket-2")
        self.assertEqual(queue.peek(), "ticket-1")
        self.assertEqual(queue.dequeue(), "ticket-1")  # FIFO
        self.assertEqual(queue.dequeue(), "ticket-2")
        self.assertTrue(queue.is_empty())

    def test_dequeue_empty_raises(self):
        with self.assertRaises(IndexError):
            Queue().dequeue()


class TestLinkedList(unittest.TestCase):
    def test_append_prepend_search_delete(self):
        linked = LinkedList()
        linked.append(2)
        linked.append(3)
        linked.prepend(1)
        self.assertEqual(linked.to_list(), [1, 2, 3])
        self.assertTrue(linked.search(2))
        self.assertFalse(linked.search(99))
        self.assertTrue(linked.delete(2))
        self.assertEqual(linked.to_list(), [1, 3])
        self.assertFalse(linked.delete(99))
        self.assertEqual(len(linked), 2)


class TestHashMap(unittest.TestCase):
    def test_put_get_update_delete(self):
        hash_map = HashMap()
        hash_map.put("name", "Sri")
        hash_map.put("city", "Arlington")
        self.assertEqual(hash_map.get("name"), "Sri")
        hash_map.put("name", "Sri Sailaja")  # update, not duplicate
        self.assertEqual(hash_map.get("name"), "Sri Sailaja")
        self.assertEqual(len(hash_map), 2)
        self.assertIn("city", hash_map)
        self.assertIsNone(hash_map.get("missing"))
        self.assertTrue(hash_map.delete("city"))
        self.assertNotIn("city", hash_map)


class TestBinarySearchTree(unittest.TestCase):
    def test_insert_search_inorder(self):
        tree = BinarySearchTree()
        for value in [5, 3, 8, 1, 4, 7, 9, 3]:  # duplicate 3 is ignored
            tree.insert(value)
        self.assertTrue(tree.search(4))
        self.assertFalse(tree.search(6))
        # Inorder traversal of a BST always gives sorted order.
        self.assertEqual(tree.inorder(), [1, 3, 4, 5, 7, 8, 9])


class TestAlgorithms(unittest.TestCase):
    def test_binary_search(self):
        numbers = [1, 3, 5, 7, 9, 11]
        self.assertEqual(binary_search(numbers, 7), 3)
        self.assertEqual(binary_search(numbers, 1), 0)
        self.assertEqual(binary_search(numbers, 4), -1)
        self.assertEqual(binary_search([], 1), -1)

    def test_merge_sort_and_quick_sort(self):
        unsorted = [5, 2, 9, 1, 7, 2]
        self.assertEqual(merge_sort(unsorted), [1, 2, 2, 5, 7, 9])
        self.assertEqual(quick_sort(unsorted), [1, 2, 2, 5, 7, 9])
        self.assertEqual(merge_sort([]), [])
        self.assertEqual(quick_sort([1]), [1])
        self.assertEqual(unsorted, [5, 2, 9, 1, 7, 2])  # input unchanged

    def test_bfs_and_dfs(self):
        graph = {"A": ["B", "C"], "B": ["D"], "C": ["D"], "D": []}
        self.assertEqual(bfs(graph, "A"), ["A", "B", "C", "D"])  # level order
        self.assertEqual(dfs(graph, "A"), ["A", "B", "D", "C"])  # deep first

    def test_fibonacci(self):
        self.assertEqual(fibonacci(0), 0)
        self.assertEqual(fibonacci(1), 1)
        self.assertEqual(fibonacci(10), 55)
        self.assertEqual(fibonacci(50), 12586269025)  # fast thanks to memo
        with self.assertRaises(ValueError):
            fibonacci(-1)


if __name__ == "__main__":
    unittest.main()
