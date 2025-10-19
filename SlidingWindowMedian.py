import heapq

class Solution:
    def medianSlidingWindow(self, nums, k):
        """
        Two heaps (max_heap + min_heap) with lazy deletion.
        """
        small, large = [], []
        delayed = {}

        def prune(heap):
            while heap and delayed.get(heap[0][1], 0):
                delayed[heap[0][1]] -= 1
                if delayed[heap[0][1]] == 0:
                    del delayed[heap[0][1]]
                heapq.heappop(heap)

        def balance():
            if len(small) > len(large) + 1:
                heapq.heappush(large, (-small[0][0], small[0][1]))
                heapq.heappop(small)
                prune(small)
            elif len(small) < len(large):
                heapq.heappush(small, (-large[0][0], large[0][1]))
                heapq.heappop(large)
                prune(large)

        def get_median():
            if k % 2:
                return float(-small[0][0])
            return (-small[0][0] + large[0][0]) / 2

        for i in range(k):
            heapq.heappush(small, (-nums[i], i))
        for _ in range(k // 2):
            heapq.heappush(large, (-small[0][0], small[0][1]))
            heapq.heappop(small)
        res = [get_median()]

        for i in range(k, len(nums)):
            num_add, num_remove = nums[i], nums[i - k]
            if num_add <= -small[0][0]:
                heapq.heappush(small, (-num_add, i))
            else:
                heapq.heappush(large, (num_add, i))
            delayed[i - k] = delayed.get(i - k, 0) + 1
            if num_remove <= -small[0][0]:
                balance()
            prune(small)
            prune(large)
            balance()
            res.append(get_median())
        return res
