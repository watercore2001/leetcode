class MedianFinder:
    def __init__(self):
        # small: max-heap (store lower half)
        # large: min-heap (store upper half)
        self.small = []
        self.large = []

    def addNum(self, num: int) -> None:
        if not self.small or num <= self.small[0]:
            self._max_push(self.small, num)
        else:
            self._min_push(self.large, num)

        # balance sizes: len(small) == len(large) or len(small) == len(large) + 1
        if len(self.small) > len(self.large) + 1:
            x = self._max_pop(self.small)
            self._min_push(self.large, x)
        elif len(self.large) > len(self.small):
            x = self._min_pop(self.large)
            self._max_push(self.small, x)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(self.small[0])
        return (self.small[0] + self.large[0]) / 2.0

    # ---------- max-heap helpers ----------
    def _max_push(self, heap, x):
        heap.append(x)
        i = len(heap) - 1
        while i > 0:
            p = (i - 1) // 2
            if heap[p] >= heap[i]:
                break
            heap[p], heap[i] = heap[i], heap[p]
            i = p

    def _max_pop(self, heap):
        top = heap[0]
        last = heap.pop()
        if heap:
            heap[0] = last
            self._max_sift_down(heap, 0)
        return top

    def _max_sift_down(self, heap, i):
        n = len(heap)
        while True:
            l = i * 2 + 1
            r = i * 2 + 2
            largest = i
            if l < n and heap[l] > heap[largest]:
                largest = l
            if r < n and heap[r] > heap[largest]:
                largest = r
            if largest == i:
                break
            heap[i], heap[largest] = heap[largest], heap[i]
            i = largest

    # ---------- min-heap helpers ----------
    def _min_push(self, heap, x):
        heap.append(x)
        i = len(heap) - 1
        while i > 0:
            p = (i - 1) // 2
            if heap[p] <= heap[i]:
                break
            heap[p], heap[i] = heap[i], heap[p]
            i = p

    def _min_pop(self, heap):
        top = heap[0]
        last = heap.pop()
        if heap:
            heap[0] = last
            self._min_sift_down(heap, 0)
        return top

    def _min_sift_down(self, heap, i):
        n = len(heap)
        while True:
            l = i * 2 + 1
            r = i * 2 + 2
            smallest = i
            if l < n and heap[l] < heap[smallest]:
                smallest = l
            if r < n and heap[r] < heap[smallest]:
                smallest = r
            if smallest == i:
                break
            heap[i], heap[smallest] = heap[smallest], heap[i]
            i = smallest
