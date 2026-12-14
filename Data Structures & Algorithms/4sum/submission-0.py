class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        nums.sort()

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                # l = j + 1
                # while l < len(nums) and nums[l] == nums[j]:
                #     l += 1
                l = j + 1
                r = len(nums) - 1

                currTarget = target - (nums[i] + nums[j])

                while l < r:
                    if nums[l] + nums[r] == currTarget:
                        if [nums[i], nums[j], nums[l], nums[r]] not in res:
                            res.append([nums[i], nums[j], nums[l], nums[r]])

                        # remove dups
                        if l + 1 < r and nums[l] == nums[l + 1]:
                            l += 1
                        if l < r - 1 and nums[r] == nums[r - 1]:
                            r -= 1
                        l += 1
                        r -= 1

                    else: 
                        # two pointer 
                        if nums[l] + nums[r] > currTarget:
                            r -= 1
                        else:
                            l += 1
        return res