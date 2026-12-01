class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        result=[]
        n=len(nums)
        for i in range(n-2):
            if nums[i]>0:#cause if all values of num are greater than 0 then no sum can  become absolute zero
                break
            if i>0 and nums[i]==nums[i-1]:## Skip duplicate values for the first element
                continue
            left=i+1
            right=n-1

            while left<right:
                total=nums[i]+nums[left]+nums[right]

                if total < 0:
                    left+=1
                elif total >0:
                    right-=1
                else:
                    result.append([nums[i],nums[left],nums[right]])
## Skip duplicate values for the second and third elements
                    while left<right and nums[left]==nums[left+1]:
                        left+=1
                    while left<right and nums[right]==nums[right-1]:
                        right-=1
                    left+=1
                    right-=1
        return result        


        