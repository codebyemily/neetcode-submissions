class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        # 3 pointers 
        # O(m + n) no extra space

        l = len(nums1) - n - 1
        e = len(nums1) - 1
        r = len(nums2) - 1

        while l >= 0 and r >= 0:
            if e < 0:
                break

            if nums1[l] > nums2[r]:
                nums1[l], nums1[e] = nums1[e], nums1[l]
                l -= 1
            else: 
                nums2[r], nums1[e] = nums1[e], nums2[r]
                r -= 1

            e -= 1

        while r >= 0:   
            nums1[e] = nums2[r]
            r -= 1
            e -= 1
        


        
