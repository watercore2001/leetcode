class Solution:
    def findKthLargest(self, nums, k: int) -> int:
        heap = []
        for x in nums:
            if len(heap) < k:
                heap.append(x)
                self._sift_up(heap, len(heap) - 1)
            elif x > heap[0]:
                heap[0] = x
                self._sift_down(heap, 0)
        return heap[0]

    def _sift_up(self, heap, i):
        while i > 0:
            p = (i - 1) // 2
            if heap[p] <= heap[i]:
                break
            heap[p], heap[i] = heap[i], heap[p]
            i = p

    def _sift_down(self, heap, i):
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
