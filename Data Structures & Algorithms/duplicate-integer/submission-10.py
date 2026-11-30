class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        sortedNums = set(nums)

        if len(nums) != len(sortedNums):
            return True
        return False