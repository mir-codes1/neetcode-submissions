class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # approach:
        #   for right in length(s)
        #   keep a left pointer that starts at 0
        #   when dupe found, shift left pointer fowards until first dupe occurence is found
        #       during this loop: decrement currSize, remove s[left] from seen
        left = right = 0
        currSize = maxSize = 0
        seen = set()
        for right in range(len(s)):
            char = s[right]
            if char in seen:
                # shift left pointer
                while s[left] != char:
                    currSize -= 1
                    seen.remove(s[left])
                    left += 1
                currSize -= 1
                left += 1
            
            currSize += 1
            maxSize = max(maxSize, currSize)
            seen.add(char)
        
        return max(maxSize, currSize)