class Solution:
    def topKFrequent(self, nums, k: int):
        freq = {}
        for x in nums:
            freq[x] = freq.get(x, 0) + 1

        heap = []  # (count, value) 最小堆，大小最多 k
        for val, cnt in freq.items():
            if len(heap) < k:
                heap.append((cnt, val))
                self._sift_up(heap, len(heap) - 1)
            elif cnt > heap[0][0]:
                heap[0] = (cnt, val)
                self._sift_down(heap, 0)

        return [val for _, val in heap]

    def _sift_up(self, heap, i):
        while i > 0:
            p = (i - 1) // 2
            if heap[p][0] <= heap[i][0]:
                break
            heap[p], heap[i] = heap[i], heap[p]
            i = p

    def _sift_down(self, heap, i):
        n = len(heap)
        while True:
            l = i * 2 + 1
            r = i * 2 + 2
            smallest = i
            if l < n and heap[l][0] < heap[smallest][0]:
                smallest = l
            if r < n and heap[r][0] < heap[smallest][0]:
                smallest = r
            if smallest == i:
                break
            heap[i], heap[smallest] = heap[smallest], heap[i]
            i = smallest
