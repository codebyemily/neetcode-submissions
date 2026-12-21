class Solution:
    def numRescueBoats(self, people: List[int], limit: int) -> int:
        people.sort()
        boats = 0 
        l, r = 0, len(people) - 1
        # [1,3,2,3,2]
        # [1, 2, 2, 3, 3]
        while l < r:
            if people[l] + people[r] <= limit:
                l += 1
                r -= 1
                boats += 1 
            elif people[l] + people[r] > limit: # i will assume that people[r] <= limit
                r -= 1
                boats += 1

        # check if one more person left
        if l == r:
            boats += 1
        return boats
            

