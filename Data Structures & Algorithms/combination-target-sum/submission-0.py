class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        result = []
        def loop(curr, index):
            summ = 0
            for num in curr:
                summ += num
            if summ == target:
                result.append(curr)
            elif summ < target:
                for i in range(index, len(nums)):
                    loop(curr + [nums[i]], i)

        loop([], 0)

        return result