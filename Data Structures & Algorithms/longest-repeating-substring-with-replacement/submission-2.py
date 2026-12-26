class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count = defaultdict(int)
        left = 0
        currSize = maxSize = 0

        for right in range(len(s)):
            char = s[right]
            count[char] += 1
            currSize += 1

            largest = 0
            for num in count:
                largest = max(largest, count[num])
            if currSize - largest > k:
                # shift left until currSize-largest <= k
                while True:
                    count[s[left]] -= 1
                    currSize -= 1
                    largest = 0
                    for num in count:
                        largest = max(largest, count[num])
                    left += 1
                    if currSize-largest <= k:
                        break
            maxSize = max(maxSize, currSize)
        return maxSize