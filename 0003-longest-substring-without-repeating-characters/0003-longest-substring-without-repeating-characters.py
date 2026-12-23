class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        max_len = 0
        char_set = set()  # Stores unique characters currently inside the window
        left = 0

        for right in range(len(s)):
            # 1. If s[right] is a duplicate, shrink window from the left until it's removed
            while s[right] in char_set:
                char_set.remove(s[left])
                left += 1
            # 2. Add the current character to the window
            char_set.add(s[right])
            # 3. Update the maximum length using our window length formula
            max_len = max(max_len, right - left + 1)

        return max_len