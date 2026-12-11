class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen=set()
        left=0
        maxi=0
        for i in range(len(s)):
            while s[i] in seen:
                seen.remove(s[left])
                left+=1

            seen.add(s[i])

            count=i-left + 1
            if maxi < count:
                maxi = count
        return maxi


        