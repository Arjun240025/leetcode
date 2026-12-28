class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        left = 0      # Left pointer of the sliding window
        zeros = 0     # Number of 0s (flips used) inside the current window
        max_len = 0   # Longest valid window of consecutive 1s found so far

        # Expand the window by moving the right pointer across nums
        for right in range(len(nums)):
            # If the incoming element is 0, we need to flip it
            if nums[right] == 0:
                zeros += 1

            # If we flipped more than k zeros, shrink the window from the left
            while zeros > k:
                if nums[left] == 0:
                    zeros -= 1  # Remove the flipped zero from our count
                left += 1       # Move left pointer forward

            # Update the maximum valid window length
            max_len = max(max_len, right - left + 1)

        return max_len