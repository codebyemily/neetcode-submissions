class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        res = []
        store = Counter(nums) # O(n)
        # num -> freq

        majority = len(nums) / 3

        for k in store.keys():
            if store[k] > majority:
                res.append(k)
        return res
            
            