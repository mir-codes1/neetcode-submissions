class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # create a hashmap, then count consecutive length
        seen = set()
        for num in nums:
            seen.add(num)
        longest = 0
        for num in seen:
            length = 1
            if num-1 not in seen:
                # track consecutive length
                curr = num
                while curr+1 in seen:
                    curr += 1
                    length += 1
            longest = max(longest, length)
        return longest