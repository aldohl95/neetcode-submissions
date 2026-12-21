class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        combi = []
        

        def backtrack(start ,total):
            if total > target:
                return
            if total == target:
                res.append(combi.copy())
                return
            
            for i in range(start, len(nums)):
                combi.append(nums[i])
                backtrack(i, total + nums[i])
                combi.pop()
        backtrack(0,0)
        return res
