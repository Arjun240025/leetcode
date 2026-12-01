class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        n=len(nums)#total length
        result=[0]*n#creates a new list named result stores  0 0 0 0 0
        left=0
        right=n-1
        pos=n-1#assign pos=last element
        while left<=right:
            left_sq=nums[left]**2
            right_sq=nums[right]**2
            
            if left_sq>right_sq:
                result[pos]=left_sq
                left+=1
            else:
                result[pos]=right_sq
                right-=1
            pos-=1
        return result