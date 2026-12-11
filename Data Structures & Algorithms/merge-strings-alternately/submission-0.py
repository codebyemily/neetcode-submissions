class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        l = 0
        r = 0
        s = ""
        curr = True 
        while l != len(word1) and r != len(word2):
            if curr: 
                s += word1[l]
                l += 1
                curr = False
            else:
                s += word2[r]
                r += 1
                curr = True 
        
        if l < len(word1):
            s += word1[l:]

        if r < len(word2):
            s += word2[r:]

        return s

        
