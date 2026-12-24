class Solution:
    def search(self, nums: List[int], target: int) -> int:
        for num in enumerate(nums):
            if num[1] == target:
                return num[0]
            
        return -1