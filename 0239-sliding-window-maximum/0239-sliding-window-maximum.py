class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:
        dq = deque()
        res = []
        for i in range(len(nums)):
            # 1 Part 1 (Front/Left): "Are you too old (outside the window)?" -> popleft()
            if dq and dq[0] <= i - k:
                dq.popleft()

            # 2 Part 2 (Back/Right): "Are you too small compared to the new element nums[i]?" -> pop()
            while dq and nums[dq[-1]] <= nums[i]:
                dq.pop()
            dq.append(i)

            # 3 Part 3 (Record): "Is the window full size (k) yet?" -> res.append(nums[dq[0]])
            if i >= k - 1:
                res.append(nums[dq[0]])
        return res