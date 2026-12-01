class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        p1 = m - 1          # Last valid element in nums1
        p2 = n - 1          # Last element in nums2
        p = m + n - 1       # Last write position in nums1

        # Compare from the back and place the larger element at p
        while p1 >= 0 and p2 >= 0:
            if nums1[p1] > nums2[p2]:
                nums1[p] = nums1[p1]
                p1 -= 1
            else:
                nums1[p] = nums2[p2]
                p2 -= 1
            p -= 1

        # If any elements remain in nums2, copy them over
        # (Remaining nums1 elements are already in their correct spot)
        while p2 >= 0:
            nums1[p] = nums2[p2]
            p2 -= 1
            p -= 1