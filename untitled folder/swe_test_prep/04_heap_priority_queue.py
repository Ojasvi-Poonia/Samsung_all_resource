"""
TOPIC: Heaps / Priority Queues — from-scratch implementation + applications

WHEN TO USE THIS PATTERN (exam wording signals):
  - "k-th largest / k-th smallest / top k / k most frequent"
  - "repeatedly take the minimum (or maximum) and process it"
  - "merge k sorted things", "running median", "schedule by priority"
  - Dijkstra's shortest path (pop the closest unvisited node) uses this too.

CORE MENTAL TEMPLATE:
  A heap is a complete binary tree stored FLAT in a list:
      parent(i) = (i-1)//2      children(i) = 2i+1, 2i+2
  push  -> append at end, _sift_up            O(log n)
  pop   -> swap root with last, _sift_down    O(log n)
  build -> _sift_down from n//2-1 down to 0   O(n)
  Python's heapq is a MIN-heap; negate values for a MAX-heap.
"""

import heapq
from collections import Counter


# ======================================================================
# PROBLEM 1: MinHeap From Scratch   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Implement a min-heap backed by a plain list, WITHOUT using heapq.
#   Support push(value), pop() (remove and return the minimum),
#   peek(), len(), and a build(iterable) constructor that heapifies
#   an arbitrary list in O(n). Popping an empty heap must raise.
# RECOGNIZE: "implement a priority queue yourself / no library allowed"
# APPROACH:
#   1. Store elements in a list; the root (minimum) sits at index 0.
#   2. push: append, then _sift_up — bubble the new value toward the
#      root while it is smaller than its parent.
#   3. pop: save root, move the LAST element to index 0, _sift_down —
#      swap it with its smaller child until both children are >= it.
#   4. build: run _sift_down on every internal node, from n//2-1
#      backwards to 0 (bottom-up heapify).
# TIME: push/pop O(log n), build O(n)   SPACE: O(n)
# ======================================================================
class MinHeap:
    def __init__(self):
        self.data = []

    def __len__(self):
        return len(self.data)

    def peek(self):
        if not self.data:
            raise IndexError("peek from empty heap")
        # Heap property guarantees the global minimum is always the root.
        return self.data[0]

    def push(self, value):
        # New value goes at the end (keeps the tree COMPLETE), then floats up.
        self.data.append(value)
        self._sift_up(len(self.data) - 1)

    def pop(self):
        if not self.data:
            raise IndexError("pop from empty heap")
        top = self.data[0]
        last = self.data.pop()  # remove from the end: O(1), tree stays complete
        if self.data:
            # Overwrite the root with the last leaf, then sink it back down.
            # We move the LAST element (not a child) so the shape stays a
            # complete tree — only the ordering needs repair, not the shape.
            self.data[0] = last
            self._sift_down(0)
        return top

    def _sift_up(self, i):
        # parent of index i lives at (i-1)//2 — that is the inverse of
        # "children of p are at 2p+1 and 2p+2".
        while i > 0:
            parent = (i - 1) // 2
            if self.data[i] < self.data[parent]:
                self.data[i], self.data[parent] = self.data[parent], self.data[i]
                i = parent
            else:
                break  # parent is already <= us: heap property restored

    def _sift_down(self, i):
        n = len(self.data)
        while True:
            left = 2 * i + 1   # left child index
            right = 2 * i + 2  # right child index
            smallest = i
            # Pick the smaller of the two children — swapping with the
            # smaller one keeps it <= the sibling it becomes parent of.
            if left < n and self.data[left] < self.data[smallest]:
                smallest = left
            if right < n and self.data[right] < self.data[smallest]:
                smallest = right
            if smallest == i:
                return  # both children >= us: done
            self.data[i], self.data[smallest] = self.data[smallest], self.data[i]
            i = smallest

    @classmethod
    def build(cls, iterable):
        """Bottom-up heapify in O(n)."""
        heap = cls()
        heap.data = list(iterable)
        n = len(heap.data)
        # Indices n//2 .. n-1 are LEAVES (a leaf's left child 2i+1 >= n),
        # and a single leaf is already a valid heap. So start at the last
        # internal node, n//2 - 1, and sift down toward index 0.
        # WHY O(n): half the nodes are leaves (0 work), a quarter sift at
        # most 1 level, an eighth at most 2 ... the series n * sum(k/2^k)
        # converges to a constant times n — cheaper than n pushes O(n log n).
        for i in range(n // 2 - 1, -1, -1):
            heap._sift_down(i)
        return heap


# ======================================================================
# PROBLEM 2: MaxHeap From Scratch   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Implement a max-heap backed by a plain list, WITHOUT using heapq.
#   Same operations as Problem 1, but pop() removes and returns the
#   MAXIMUM. Write it in full — exams ask for both directions.
# RECOGNIZE: "repeatedly extract the largest / highest priority first"
# APPROACH:
#   1. Identical index math: parent (i-1)//2, children 2i+1 / 2i+2.
#   2. Reverse every comparison: a child floats up while it is GREATER
#      than its parent; a node sinks by swapping with its LARGER child.
#   3. build() is the same bottom-up O(n) heapify.
# TIME: push/pop O(log n), build O(n)   SPACE: O(n)
# ======================================================================
class MaxHeap:
    def __init__(self):
        self.data = []

    def __len__(self):
        return len(self.data)

    def peek(self):
        if not self.data:
            raise IndexError("peek from empty heap")
        return self.data[0]  # root holds the MAXIMUM this time

    def push(self, value):
        self.data.append(value)
        self._sift_up(len(self.data) - 1)

    def pop(self):
        if not self.data:
            raise IndexError("pop from empty heap")
        top = self.data[0]
        last = self.data.pop()
        if self.data:
            self.data[0] = last
            self._sift_down(0)
        return top

    def _sift_up(self, i):
        while i > 0:
            parent = (i - 1) // 2
            # Flipped comparison: bubble up while BIGGER than the parent.
            if self.data[i] > self.data[parent]:
                self.data[i], self.data[parent] = self.data[parent], self.data[i]
                i = parent
            else:
                break

    def _sift_down(self, i):
        n = len(self.data)
        while True:
            left = 2 * i + 1
            right = 2 * i + 2
            largest = i
            # Flipped comparison: swap with the LARGER child.
            if left < n and self.data[left] > self.data[largest]:
                largest = left
            if right < n and self.data[right] > self.data[largest]:
                largest = right
            if largest == i:
                return
            self.data[i], self.data[largest] = self.data[largest], self.data[i]
            i = largest

    @classmethod
    def build(cls, iterable):
        heap = cls()
        heap.data = list(iterable)
        for i in range(len(heap.data) // 2 - 1, -1, -1):
            heap._sift_down(i)
        return heap


# ======================================================================
# PROBLEM 3: Heap Sort   [Easy]
# ----------------------------------------------------------------------
# QUESTION:
#   Sort an array of integers in ascending order using a heap you
#   built yourself (no sorted(), no list.sort()).
# RECOGNIZE: "sort using a heap" / need guaranteed O(n log n) sort
# APPROACH:
#   1. build() the MinHeap from the whole array — O(n).
#   2. pop() n times; values come out in ascending order — n * O(log n).
# TIME: O(n log n)   SPACE: O(n) for the heap copy
# ======================================================================
def heap_sort(nums):
    heap = MinHeap.build(nums)  # O(n) bottom-up heapify
    # Each pop returns the current minimum, so successive pops
    # are exactly the sorted order. Total: n pops * O(log n) each.
    return [heap.pop() for _ in range(len(heap))]


# ======================================================================
# PROBLEM 4: heapq Cheat-Sheet   [Easy]
# ----------------------------------------------------------------------
# QUESTION:
#   Demonstrate every heapq idiom you will actually type in the exam:
#   heappush/heappop, in-place O(n) heapify, (priority, item) tuples,
#   and the negate-everything trick for a max-heap.
# RECOGNIZE: any heap problem where the library IS allowed — use this,
#   not a hand-rolled class; it is faster to write and battle-tested.
# APPROACH:
#   1. heapq works on a plain list; heap[0] is always the minimum.
#   2. heapify(list) is O(n) and IN-PLACE (returns None!).
#   3. Tuples compare element-wise, so (priority, item) sorts by
#      priority first — a free priority queue.
#   4. heapq has no max-heap: push -x, and negate again on pop.
# TIME: push/pop O(log n), heapify O(n)   SPACE: O(n)
# ======================================================================
def heapq_cheatsheet():
    results = {}

    # --- heappush / heappop: heap[0] is always the smallest ---
    heap = []
    for value in [5, 1, 4]:
        heapq.heappush(heap, value)
    results["pop_order"] = [heapq.heappop(heap) for _ in range(3)]

    # --- heapify: O(n), IN-PLACE. Common exam bug: writing
    #     nums = heapq.heapify(nums)  -> nums becomes None! ---
    nums = [9, 3, 7, 1]
    heapq.heapify(nums)
    results["heapified_root"] = nums[0]  # minimum now at index 0

    # --- tuples compare element-wise: (priority, item) => min priority
    #     pops first. Keep priority FIRST in the tuple. ---
    tasks = []
    heapq.heappush(tasks, (2, "write tests"))
    heapq.heappush(tasks, (1, "read problem"))
    heapq.heappush(tasks, (3, "submit"))
    results["first_task"] = heapq.heappop(tasks)[1]

    # --- MAX-heap by negation: store -x so the "smallest" stored value
    #     is the largest real value; negate again when popping. ---
    values = [4, 10, 2]
    max_heap = [-v for v in values]
    heapq.heapify(max_heap)
    results["max_value"] = -heapq.heappop(max_heap)

    return results


# ======================================================================
# PROBLEM 5: Kth Largest Element in an Array   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given an integer array nums and an integer k, return the k-th
#   LARGEST element (in sorted order, not the k-th distinct value).
#   Example: nums = [3,2,1,5,6,4], k = 2  ->  5.
# RECOGNIZE: "k-th largest / smallest" without needing a full sort
# APPROACH:
#   1. Keep a MIN-heap holding at most k elements.
#   2. Push every number; when the heap exceeds size k, pop the min.
#   3. The heap ends up holding exactly the k LARGEST numbers, and the
#      ROOT (the smallest of those k) is the k-th largest overall.
#   WHY a MIN-heap for the LARGEST: popping always evicts the smallest
#   survivor, so only big values live long enough to stay in the heap.
# TIME: O(n log k)   SPACE: O(k)
# ======================================================================
def kth_largest(nums, k):
    heap = []  # min-heap of the k largest values seen so far
    for value in nums:
        heapq.heappush(heap, value)
        if len(heap) > k:
            # Evict the smallest — it can no longer be in the top k.
            heapq.heappop(heap)
    # Root = smallest of the k largest = the k-th largest element.
    return heap[0]


# ======================================================================
# PROBLEM 6: Top K Frequent Elements   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   Given an integer array nums and an integer k, return the k values
#   that appear most frequently. Any order is acceptable.
#   Example: nums = [1,1,1,2,2,3], k = 2  ->  [1, 2].
# RECOGNIZE: "k most frequent / most common" — count first, then heap
# APPROACH:
#   1. Counter(nums) gives {value: count} in O(n).
#   2. Same size-k min-heap trick as Problem 5, but on (count, value)
#      tuples — tuples compare by count first, so the least-frequent
#      survivor sits at the root and gets evicted.
#   3. Whatever remains in the heap are the k most frequent values.
# TIME: O(n log k)   SPACE: O(n) for the counter
# ======================================================================
def top_k_frequent(nums, k):
    counts = Counter(nums)
    heap = []  # min-heap of (count, value): root = least frequent kept
    for value, count in counts.items():
        heapq.heappush(heap, (count, value))
        if len(heap) > k:
            heapq.heappop(heap)  # evict the current least-frequent
    return [value for count, value in heap]


# ======================================================================
# PROBLEM 7: Merge K Sorted Lists   [Medium]
# ----------------------------------------------------------------------
# QUESTION:
#   You are given k lists, each already sorted ascending. Merge them
#   into one sorted list.
#   Example: [[1,4,5], [1,3,4], [2,6]]  ->  [1,1,2,3,4,4,5,6].
# RECOGNIZE: "merge k sorted ..." — a heap picks the global minimum
#   among the k current heads in O(log k) instead of scanning all k.
# APPROACH:
#   1. Seed the heap with each list's FIRST element as a tuple
#      (value, list_index, element_index). The two indices let us find
#      the successor; list_index also breaks value ties so tuples never
#      compare beyond comparable ints.
#   2. Pop the smallest, append it to the output.
#   3. Push that same list's NEXT element (if any). The heap always
#      holds at most one "candidate" per list.
# TIME: O(N log k), N = total elements   SPACE: O(k) for the heap
# ======================================================================
def merge_k_sorted(lists):
    heap = []
    for list_index, lst in enumerate(lists):
        if lst:  # skip empty lists — they contribute nothing
            heap.append((lst[0], list_index, 0))
    heapq.heapify(heap)  # O(k) — cheaper than k pushes

    merged = []
    while heap:
        value, list_index, element_index = heapq.heappop(heap)
        merged.append(value)
        next_index = element_index + 1
        if next_index < len(lists[list_index]):
            # Replace the consumed head with its successor from the
            # SAME list, keeping one candidate per non-exhausted list.
            heapq.heappush(heap, (lists[list_index][next_index],
                                  list_index, next_index))
    return merged


# ======================================================================
# PROBLEM 8: Find Median from Data Stream   [Hard]
# ----------------------------------------------------------------------
# QUESTION:
#   Numbers arrive one at a time. After each arrival you must be able
#   to report the median of everything seen so far in O(1), with
#   inserts in O(log n).
# RECOGNIZE: "running / streaming median", "median after each insert"
# APPROACH:
#   1. Split the numbers into two halves:
#        low  = MAX-heap (via negation) holding the SMALLER half
#        high = MIN-heap holding the LARGER half
#      INVARIANT A: every element of low <= every element of high.
#      INVARIANT B: len(low) == len(high) or len(low) == len(high) + 1.
#   2. Insert: push into low, then move low's max into high (restores
#      invariant A no matter where the new number belonged), then if
#      high got too big move its min back to low (restores B).
#   3. Median: odd count -> root of low; even -> average of both roots.
# TIME: O(log n) per insert, O(1) median   SPACE: O(n)
# ======================================================================
class MedianFinder:
    def __init__(self):
        self.low = []   # max-heap via negation: smaller half of the data
        self.high = []  # min-heap: larger half of the data

    def add(self, num):
        # Always enter through low, then hand low's maximum to high.
        # This guarantees invariant A even if num belonged in high:
        # the value crossing over is the largest of the lower half.
        heapq.heappush(self.low, -num)
        heapq.heappush(self.high, -heapq.heappop(self.low))
        # Rebalance sizes (invariant B): low is allowed ONE extra element
        # so an odd-count median is simply low's root.
        if len(self.high) > len(self.low):
            heapq.heappush(self.low, -heapq.heappop(self.high))

    def median(self):
        if not self.low:
            raise IndexError("median of empty stream")
        if len(self.low) > len(self.high):
            return float(-self.low[0])  # odd count: extra element is in low
        # Even count: median straddles the two halves.
        return (-self.low[0] + self.high[0]) / 2.0


# ======================================================================
# TESTS
# ======================================================================
if __name__ == "__main__":
    # ---------- Problem 1: MinHeap ----------
    heap = MinHeap()
    for value in [5, 3, 8, 1]:
        heap.push(value)
    assert heap.peek() == 1
    assert [heap.pop() for _ in range(4)] == [1, 3, 5, 8]
    assert len(heap) == 0

    built = MinHeap.build([5, 2, 7, 1, 9, 3])
    assert [built.pop() for _ in range(6)] == [1, 2, 3, 5, 7, 9]

    # Edge: popping an empty heap must raise IndexError.
    try:
        MinHeap().pop()
        raise AssertionError("expected IndexError on empty pop")
    except IndexError:
        pass
    single = MinHeap.build([42])  # edge: single element, no internal nodes
    assert single.pop() == 42 and len(single) == 0
    print("PASS: MinHeap From Scratch")

    # ---------- Problem 2: MaxHeap ----------
    heap = MaxHeap()
    for value in [5, 3, 8, 1]:
        heap.push(value)
    assert heap.peek() == 8
    assert [heap.pop() for _ in range(4)] == [8, 5, 3, 1]

    built = MaxHeap.build([5, 2, 7, 1, 9, 3])
    assert [built.pop() for _ in range(6)] == [9, 7, 5, 3, 2, 1]

    # Edge: duplicates must all come out, in order.
    dupes = MaxHeap.build([4, 4, 4, 1])
    assert [dupes.pop() for _ in range(4)] == [4, 4, 4, 1]
    try:
        MaxHeap().peek()
        raise AssertionError("expected IndexError on empty peek")
    except IndexError:
        pass
    print("PASS: MaxHeap From Scratch")

    # ---------- Problem 3: Heap Sort ----------
    assert heap_sort([3, 1, 2]) == [1, 2, 3]
    assert heap_sort([5, 1, 4, 1, 5, 9, 2, 6]) == [1, 1, 2, 4, 5, 5, 6, 9]
    assert heap_sort([]) == []          # edge: empty input
    assert heap_sort([7]) == [7]        # edge: single element
    print("PASS: Heap Sort")

    # ---------- Problem 4: heapq Cheat-Sheet ----------
    results = heapq_cheatsheet()
    assert results["pop_order"] == [1, 4, 5]
    assert results["heapified_root"] == 1
    assert results["first_task"] == "read problem"
    assert results["max_value"] == 10
    # Edge: heapify returns None (in-place) — a classic exam trap.
    trap = [3, 1]
    assert heapq.heapify(trap) is None and trap[0] == 1
    print("PASS: heapq Cheat-Sheet")

    # ---------- Problem 5: Kth Largest ----------
    assert kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4
    assert kth_largest([1], 1) == 1                 # edge: single element
    assert kth_largest([2, 1], 2) == 1              # edge: k == len(nums)
    print("PASS: Kth Largest Element")

    # ---------- Problem 6: Top K Frequent ----------
    assert set(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}
    assert top_k_frequent([7], 1) == [7]            # edge: single element
    assert set(top_k_frequent([4, 4, 5, 5, 6], 3)) == {4, 5, 6}  # k == distinct
    print("PASS: Top K Frequent Elements")

    # ---------- Problem 7: Merge K Sorted Lists ----------
    assert merge_k_sorted([[1, 4, 5], [1, 3, 4], [2, 6]]) == [1, 1, 2, 3, 4, 4, 5, 6]
    assert merge_k_sorted([[], [1], []]) == [1]     # edge: empty sublists
    assert merge_k_sorted([]) == []                 # edge: no lists at all
    assert merge_k_sorted([[2], [1], [3]]) == [1, 2, 3]
    print("PASS: Merge K Sorted Lists")

    # ---------- Problem 8: Median from Data Stream ----------
    finder = MedianFinder()
    finder.add(1)
    assert finder.median() == 1.0                   # edge: single element
    finder.add(2)
    assert finder.median() == 1.5
    finder.add(3)
    assert finder.median() == 2.0

    # Second stream with negatives and out-of-order arrivals.
    finder2 = MedianFinder()
    for num, expected in [(5, 5.0), (-1, 2.0), (3, 3.0), (-2, 1.0), (10, 3.0)]:
        finder2.add(num)
        assert finder2.median() == expected
    try:
        MedianFinder().median()
        raise AssertionError("expected IndexError on empty stream")
    except IndexError:
        pass
    print("PASS: Find Median from Data Stream")

    print("ALL TESTS PASSED")
