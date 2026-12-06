class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        # brute force
        res = 0
        currSum = 0
        prefixSums = defaultdict(int)
        prefixSums[0] = 1
        n = len(nums)
        # [0, 2, 1, 2, 4] 
        # [0, -1, -2, -1]
       
        for num in nums:
            currSum += num
            diff = currSum - k
            res += prefixSums[diff]
            
            # Have we previously seen a prefix sum that allows the numbers between then and now to add up to k?
            prefixSums[currSum] = 1 + prefixSums[currSum]
        return res