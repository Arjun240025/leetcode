class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        window_sum=sum(nums[:k])
        max_sum=window_sum#initializeeze the max sum to the first accuired iwndow_sum
        for i in range(k,len(nums)):
            window_sum+=nums[i]-nums[i-k]#arr[i]=new upcoming element and arr[i-k]=old removing from the window element
            max_sum=max(max_sum,window_sum)
        return max_sum/k