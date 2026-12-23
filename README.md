# Python Data Structures & Algorithms

Core data structures and algorithms implemented from scratch in Python — a portfolio/practice project to demonstrate CS fundamentals for entry-level roles.

## Topics Covered
- Arrays/lists and how Python lists work under the hood
- Linked lists (nodes, references, head insertion)
- Stacks (LIFO) and queues (FIFO) — like undo history and support ticket queues
- Hash maps (hashing, buckets, collisions handled by chaining)
- Binary search trees (insert, search, inorder traversal = sorted order)
- Graphs: breadth-first search (BFS) and depth-first search (DFS)
- Searching: binary search on a sorted list
- Sorting: merge sort and quick sort
- Recursion and memoization (Fibonacci)
- Big-O time complexity (table below)

| Operation | Average time | Notes |
|---|---|---|
| Stack push/pop | O(1) | Top of stack only |
| Queue enqueue/dequeue | O(1) | Front-index tracking, no list shifting |
| Linked list search | O(n) | Must walk node by node |
| Hash map get/put | O(1) | O(n) worst case with many collisions |
| BST search/insert | O(log n) | O(n) if the tree becomes unbalanced |
| Binary search | O(log n) | Input must be sorted |
| Merge sort | O(n log n) | Always; uses O(n) extra space |
| Quick sort | O(n log n) | O(n²) worst case with bad pivots |
| BFS / DFS | O(V + E) | Visits every vertex and edge once |

## Tech Stack
- Python 3 (standard library only)
- `unittest` for tests

## Project Structure
```
data_structures.py   # Stack, Queue, LinkedList, HashMap, BinarySearchTree
algorithms.py        # binary_search, merge_sort, quick_sort, bfs, dfs, fibonacci
test_dsa.py          # 11 unit tests covering every structure/algorithm
```

## How to Run
```bash
python3 -m unittest test_dsa -v
```

## Example Output
Real output from running the code:
```
Stack pop (LIFO): ticket-2
BST inorder (sorted): [1, 3, 4, 5, 8]
binary_search([1,3,5,7,9], 7): 3
merge_sort([5,2,9,1]): [1, 2, 5, 9]
bfs: ['A', 'B', 'C', 'D']
fibonacci(10): 55
```
Tests: `Ran 11 tests ... OK`

## What I Learned / Interview Talking Points
- I can explain *why* a hash map is fast on average and what a collision is, instead of just using `dict` without knowing how it works.
- BFS uses a queue and finds shortest paths in unweighted graphs; DFS uses recursion/a stack and explores deep first — I can trace both by hand on a small graph.
- Sorting is a trade-off: merge sort guarantees O(n log n) but uses extra memory; quick sort is usually fast but has an O(n²) worst case.
- Memoization turns exponential recursion into linear time by storing results — a simple first step toward dynamic programming.
- These structures map to my support experience too: ticket queues are FIFO, undo/escalation history behaves like a stack.

## Future Improvements
- Add a balanced tree (AVL) or heap/priority queue
- Add Dijkstra's shortest path with weighted edges
- Benchmark structures against Python built-ins (`list`, `dict`, `collections.deque`)
