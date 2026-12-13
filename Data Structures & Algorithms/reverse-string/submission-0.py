class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        a, b = 0, len(s)-1

        while a < b:
            temp = s[a]
            s[a] = s[b]
            s[b] = temp

            a += 1
            b -= 1