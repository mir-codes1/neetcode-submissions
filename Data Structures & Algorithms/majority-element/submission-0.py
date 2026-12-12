class Solution:
    def majorityElement(self, nums: List[int]) -> int:

        majority = len(nums)/2
        seen = defaultdict(int)

        for num in nums:
            seen[num] += 1
            if seen[num] > majority:
                return num
                