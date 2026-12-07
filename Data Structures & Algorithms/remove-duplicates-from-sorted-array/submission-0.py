class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:
        arr = []

        for i in range(len(nums) - 1):
            if nums[i] == nums[i + 1]:
                arr.append(i)

        for i in reversed(arr):
            nums.pop(i)

        return len(nums)
            


            
                