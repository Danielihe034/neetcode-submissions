class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        result = []
        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                result.append(seen[diff])
                result.append(i)
                return result
            seen[num] = i
        return result

