class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        
        # binary search 
        # expand outwards 

        # sliding window 
        # always keep array to size k
        
        l, r = 0, len(arr) - 1
        

        while l <= r: 
            m = (r + l) // 2 

            if x > arr[m]:
                l = m + 1
            elif x < arr[m]:
                arr[m] 
                r = m - 1
            else: 
                l = m - 1
                r = m
                break
        
        # when binary search ends, the x is between r and l

        if l > r: 
            l, r = r, l

        res = []

        while len(res) < k:
            if l >= 0 and r < len(arr):
                if abs(arr[l] - x) <= abs(arr[r] - x):
                    res.insert(0, arr[l])
                    l -= 1
                elif abs(arr[l] - x) > abs(arr[r] - x):
                    res.append(arr[r])
                    r += 1
            else: 
                while l >= 0 and len(res) < k:
                    res.insert(0, arr[l])
                    l -= 1
                while r < len(arr) and len(res) < k:
                    res.append(arr[r])
                    r += 1
        return res
            



            