class Solution:
    def findMin(self, nums: List[int]) -> int:
        # run bolstered binary search

        a, b = 0, len(nums)-1

        while a < b:
            # if a < b then curr array is sorted -> proceed with regular binary search
            # if not a < b then:
            #   enforce that a MUST be less than b
            #   if center < b then b = center
            #   elif center > b then a = center + 1

            # Subarray [a...b] is already strictly sorted -> nums[a] is the minimum
            if nums[a] < nums[b]:
                return nums[a]

            center = (a + b) // 2

            # Pivot is in the left half (including center)
            if nums[center] < nums[b]:
                b = center
            # Pivot is strictly in the right half
            else:
                a = center + 1

        return nums[a]