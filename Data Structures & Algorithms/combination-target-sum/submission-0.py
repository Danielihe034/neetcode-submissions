class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        level = []
        def helper(start, comboSum):
            if comboSum == target:
                res.append(level.copy())
                return
            if comboSum > target:
                return
            
            for i in range(start, len(nums)):
                level.append(nums[i])
                helper(i, comboSum + nums[i])
                level.pop()
        helper(0,0)
        return res