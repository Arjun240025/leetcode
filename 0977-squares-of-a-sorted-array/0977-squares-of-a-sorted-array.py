class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        # nums.sort()
        for i in range(len(nums)):
            nums[i]=nums[i]**2
        nums.sort()
        return nums
        