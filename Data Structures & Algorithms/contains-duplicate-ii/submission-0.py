from collections import Counter

class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:
        if len(set(nums)) == len(nums):
            return False

        count = {}
        for i in range(len(nums)):
            count[nums[i]] = (1 + count.get(nums[i], (0, 0))[0], i) 

        # for every number where freq > 1 (duplicate exists), check to see if the duplicate exists within the k boundary, return True else if not return False 

        for key, tup in count.items():
            val, indice = tup
            if val > 1: 
                for i in range(indice - k, indice + k + 1):
                    if i >= 0 and i < len(nums) and i != indice and nums[i] == key: 
                        return True 
        return False



