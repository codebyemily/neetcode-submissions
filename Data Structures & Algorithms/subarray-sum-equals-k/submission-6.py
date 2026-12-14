class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        store = {0 : 1} # diff --> counts # of differences
        # (0, 1), (2, 3), (-1, 1)
        # 
        res = 0 # 2
        curr = 0

        for i in range(len(nums)):
            curr += nums[i]
            diff = curr - k

            if store.get(diff, 0):
                res += store[diff]

            store[curr] = 1 + store.get(curr, 0)
        return res

        