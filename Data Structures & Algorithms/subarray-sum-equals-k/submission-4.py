class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # brute force
        res = 0
        currSum = 0
        prefixSums = defaultdict()
        prefixSums[0] = 1
        n = len(nums)
        # [0, 2, 1, 2, 4] 
        # [0, -1, -2, -1]
       
        for num in nums:
            currSum += num
            diff = currSum - k
            res += prefixSums.get(diff, 0)
            prefixSums[currSum] = 1 + prefixSums.get(currSum, 0)
        return res