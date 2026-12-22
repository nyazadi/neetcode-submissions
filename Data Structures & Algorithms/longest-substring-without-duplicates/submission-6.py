class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = ans = 0 
        charSet = set()

        for r in range(len(s)): 
            while s[r] in charSet: 
                charSet.remove(s[left])
                left+=1
            charSet.add(s[r])
            ans = max(ans, r-left+1)
        return ans






        