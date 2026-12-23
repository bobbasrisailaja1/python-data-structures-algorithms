"""Classic entry-level algorithms, implemented from scratch.

Covers searching, sorting, graph traversal, and recursion with
memoization. Each function notes its time complexity (Big-O).
"""

from collections import deque


def binary_search(sorted_list, target):
    """Search a SORTED list by repeatedly halving the search range.

    Returns the index of target, or -1 if not found.
    Time: O(log n). Space: O(1).
    Example: binary_search([1, 3, 5, 7], 5) -> 2
    """
    low = 0
    high = len(sorted_list) - 1
    while low <= high:
        mid = (low + high) // 2
        if sorted_list[mid] == target:
            return mid
        if sorted_list[mid] < target:
            low = mid + 1   # target is in the right half
        else:
            high = mid - 1  # target is in the left half
    return -1


def merge_sort(items):
    """Sort by splitting the list in half, sorting each half, merging.

    Time: O(n log n) in all cases. Space: O(n).
    Returns a new sorted list; the input is not changed.
    """
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left, right):
    merged = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(items):
    """Sort by picking a pivot and partitioning smaller/larger items.

    Time: O(n log n) average, O(n^2) worst case (bad pivots).
    Returns a new sorted list; the input is not changed.
    """
    if len(items) <= 1:
        return list(items)
    pivot = items[len(items) // 2]
    smaller = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    larger = [x for x in items if x > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


def bfs(graph, start):
    """Breadth-First Search: visit level by level using a queue.

    graph is a dict like {"A": ["B", "C"], "B": ["D"], ...}.
    Returns the order nodes were visited.
    Time: O(V + E) — every vertex and edge is touched once.
    Useful for: shortest path in an unweighted graph, level-order scans.
    """
    visited = []
    seen = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        visited.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return visited


def dfs(graph, start):
    """Depth-First Search: go as deep as possible first, then backtrack.

    Implemented recursively. Returns the order nodes were visited.
    Time: O(V + E).
    Useful for: exploring paths, detecting cycles, topological tasks.
    """
    visited = []
    seen = set()

    def visit(node):
        seen.add(node)
        visited.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in seen:
                visit(neighbor)

    visit(start)
    return visited


def fibonacci(n, _memo=None):
    """Return the nth Fibonacci number (fib(0)=0, fib(1)=1).

    Plain recursion recomputes the same values many times (O(2^n)).
    Memoization stores each result once, making it O(n).
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    if _memo is None:
        _memo = {}
    if n in _memo:
        return _memo[n]
    if n <= 1:
        result = n
    else:
        result = fibonacci(n - 1, _memo) + fibonacci(n - 2, _memo)
    _memo[n] = result
    return result
