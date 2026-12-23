"""Basic data structures implemented from scratch for learning purposes.

Each class is intentionally simple and readable. The goal is to show
how the structure works internally, not to replace Python's built-ins.
"""


class Stack:
    """Last-In, First-Out (LIFO) stack.

    Real-world example: the Undo button, or the browser Back button.
    push/pop/peek are all O(1).
    """

    def __init__(self):
        self._items = []

    def push(self, item):
        """Add an item to the top of the stack."""
        self._items.append(item)

    def pop(self):
        """Remove and return the top item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """Return the top item without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self):
        return len(self._items) == 0

    def __len__(self):
        return len(self._items)


class Queue:
    """First-In, First-Out (FIFO) queue.

    Real-world example: a support ticket queue — first ticket in,
    first ticket handled. enqueue/dequeue are O(1) amortized here
    because we track a front index instead of shifting the list.
    """

    def __init__(self):
        self._items = []
        self._front = 0  # index of the oldest item still in the queue

    def enqueue(self, item):
        """Add an item to the back of the queue."""
        self._items.append(item)

    def dequeue(self):
        """Remove and return the front item. Raises IndexError if empty."""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        item = self._items[self._front]
        self._front += 1
        # Occasionally drop the used-up prefix so memory does not grow forever.
        if self._front > 100 and self._front * 2 >= len(self._items):
            self._items = self._items[self._front:]
            self._front = 0
        return item

    def peek(self):
        """Return the front item without removing it."""
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._items[self._front]

    def is_empty(self):
        return self._front >= len(self._items)

    def __len__(self):
        return len(self._items) - self._front


class _Node:
    """One node in a linked list: a value plus a link to the next node."""

    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    """Singly linked list.

    Unlike a Python list (array), nodes are scattered in memory and
    connected by references. Inserting at the head is O(1), but finding
    an item by index is O(n) because you must walk the chain.
    """

    def __init__(self):
        self.head = None
        self._size = 0

    def append(self, value):
        """Add a value at the end. O(n) — we walk to the last node."""
        new_node = _Node(value)
        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next is not None:
                current = current.next
            current.next = new_node
        self._size += 1

    def prepend(self, value):
        """Add a value at the front. O(1)."""
        new_node = _Node(value)
        new_node.next = self.head
        self.head = new_node
        self._size += 1

    def search(self, value):
        """Return True if value is in the list. O(n)."""
        current = self.head
        while current is not None:
            if current.value == value:
                return True
            current = current.next
        return False

    def delete(self, value):
        """Delete the first occurrence of value. Return True if deleted."""
        if self.head is None:
            return False
        if self.head.value == value:
            self.head = self.head.next
            self._size -= 1
            return True
        current = self.head
        while current.next is not None:
            if current.next.value == value:
                current.next = current.next.next
                self._size -= 1
                return True
            current = current.next
        return False

    def to_list(self):
        """Return the values as a normal Python list, in order."""
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values

    def __len__(self):
        return self._size


class HashMap:
    """A very simple hash map (like a mini dict) using chaining.

    Keys are hashed into a fixed number of buckets. Each bucket holds
    a list of (key, value) pairs, so collisions (two keys landing in
    the same bucket) are handled by storing both in that bucket's list.
    Average put/get: O(1). Worst case (many collisions): O(n).
    """

    def __init__(self, capacity=16):
        self._capacity = capacity
        self._buckets = [[] for _ in range(capacity)]
        self._size = 0

    def _bucket_index(self, key):
        return hash(key) % self._capacity

    def put(self, key, value):
        """Insert or update key -> value."""
        bucket = self._buckets[self._bucket_index(key)]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                bucket[i] = (key, value)  # update existing key
                return
        bucket.append((key, value))
        self._size += 1

    def get(self, key, default=None):
        """Return the value for key, or default if the key is missing."""
        bucket = self._buckets[self._bucket_index(key)]
        for existing_key, value in bucket:
            if existing_key == key:
                return value
        return default

    def delete(self, key):
        """Delete key. Return True if it existed."""
        bucket = self._buckets[self._bucket_index(key)]
        for i, (existing_key, _) in enumerate(bucket):
            if existing_key == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def __contains__(self, key):
        sentinel = object()
        return self.get(key, sentinel) is not sentinel

    def __len__(self):
        return self._size


class _TreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    """Binary Search Tree (BST).

    Rule: every value in the left subtree is smaller than the node,
    every value in the right subtree is larger. That makes search
    fast — each step discards half the remaining tree (O(log n) on
    average, O(n) if the tree becomes a straight line).
    Duplicate values are ignored.
    """

    def __init__(self):
        self.root = None

    def insert(self, value):
        """Insert a value, keeping the BST ordering rule."""
        self.root = self._insert(self.root, value)

    def _insert(self, node, value):
        if node is None:
            return _TreeNode(value)
        if value < node.value:
            node.left = self._insert(node.left, value)
        elif value > node.value:
            node.right = self._insert(node.right, value)
        # value == node.value: duplicate, do nothing
        return node

    def search(self, value):
        """Return True if value is in the tree."""
        node = self.root
        while node is not None:
            if value == node.value:
                return True
            node = node.left if value < node.value else node.right
        return False

    def inorder(self):
        """Return values in sorted order (left, node, right traversal)."""
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node is None:
            return
        self._inorder(node.left, result)
        result.append(node.value)
        self._inorder(node.right, result)
