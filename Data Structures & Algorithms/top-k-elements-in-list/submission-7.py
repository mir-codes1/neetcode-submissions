class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        occurrences = defaultdict(int)
        for num in nums:
            occurrences[num] += 1
        
        buckets = [[] for _ in range(len(nums) + 1)]

        for num in occurrences.keys():
            buckets[occurrences[num]].append(num)
        
        result = []
        for i in range(len(buckets)-1, 0, -1):
            for num in buckets[i]:
                if k == 0:
                    return result
                result.append(num)
                k -= 1
        return result