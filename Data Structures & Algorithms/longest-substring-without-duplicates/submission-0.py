class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        maxLength = 0
        n = len(s)
        mySet = set()

        for right in range(n):
            while s[right] in mySet:
                mySet.remove(s[left])
                left += 1
            
            mySet.add(s[right])
            maxLength = max(maxLength, right - left + 1)
        
        return maxLength