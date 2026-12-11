class Solution:
    def validPalindrome(self, s: str) -> bool:
        l, r = 0, len(s) - 1
        res = True
        deleted = False
        
        def isPali(l, r):
            while l < r: 
                if s[l] == s[r]:
                    l += 1 
                    r -= 1 
                else: 
                    return False
            return True 

        while l < r: 
            if s[l] == s[r]:
                l += 1 
                r -= 1 
                continue

            if not deleted:
                return isPali(l + 1, r) or isPali(l, r - 1)
            else: 
                return False
        return True

