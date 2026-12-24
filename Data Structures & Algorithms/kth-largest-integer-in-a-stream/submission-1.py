import heapq

class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.heap = nums
        heapq.heapify(self.heap)
        while(len(self.heap) > k):
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)     # si moins de k éléments, on ajoute
        elif val > self.heap[0]:
            heapq.heappop(self.heap)           # enlève le plus petit
            heapq.heappush(self.heap, val)     # ajoute la nouvelle valeur
        
        return self.heap[0]                    # le kᵗʰ plus grand


            
