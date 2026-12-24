class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        nums_2 = set(nums)
        if len(nums) > len(nums_2):
            return True
        else:
            return False