class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights) 

        while l < r: 
            m = (r + l) // 2 

            currDays = 1
            currWeight = 0

            for i in range(len(weights)):
                weight = weights[i]

                if currWeight + weight > m: 
                    currDays += 1 
                    currWeight = 0
                currWeight += weight 

            if currDays > days:  
                l = m + 1
            elif currDays <= days: 
                r = m 
        return l

