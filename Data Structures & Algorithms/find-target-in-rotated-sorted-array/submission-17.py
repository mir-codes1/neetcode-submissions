class Solution:
    def search(self, nums: List[int], target: int) -> int:
        # approach: find pivot -> run binary search on the half we know target lives in
        a, b = 0, len(nums) - 1

        if len(nums) <= 2 and (nums[a] != target and nums[b] != target):
            return -1

        # pivot occurs at the smallest number
        # find pivot (target = min)
        minimum = 0
        while a < b:
            center = (a + b) // 2

            if nums[a] < nums[b]:
                minimum = a
                break

            if nums[a] == target:
                return a
            if nums[b] == target:
                return b

            if nums[center - 1] > nums[center]:
                minimum = center
                break
            elif nums[center] >= nums[a]:  # FIX 1: >= prevents infinite loop when center == a
                a = center + 1
            elif nums[center] < nums[b]:
                b = center - 1

        # find target
        result = -1

        if nums[minimum] == target:
            return minimum
        
        if nums[len(nums)-1] >= target:  # FIX 2: >= handles target == nums[-1] safely
            a = minimum+1
            b = len(nums)-1
        elif nums[len(nums)-1] < target:
            a = 0
            b = minimum-1

        while a <= b:  # FIX 3: <= catches single-element subarrays
            center = (a+b)//2
            if nums[a] == target:
                result = a
                break
            if nums[b] == target:
                result = b
                break

            if nums[center] == target:
                result = center
                break
            elif nums[center] > target:
                b = center - 1
            else:
                a = center + 1

        return result