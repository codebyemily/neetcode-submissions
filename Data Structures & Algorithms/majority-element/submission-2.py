class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        count = Counter(nums)

        bestV = -float('inf')
        bestK = 0
        for k, v in count.items():
            if v > bestV:
                bestK = k
                bestV = v
        return bestK

