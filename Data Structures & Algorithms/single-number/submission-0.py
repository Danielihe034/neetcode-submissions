class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        hashMap = {}
        for i in range(len(nums)):
            hashMap[nums[i]] = hashMap.get(nums[i], 0) + 1
        for key, value in hashMap.items():
            if value == 1:
                return key
        return -1