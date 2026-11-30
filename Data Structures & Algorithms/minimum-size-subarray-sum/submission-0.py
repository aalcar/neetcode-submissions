class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        """
        window'll grow whenever we're not >= target
        - make total 
        window'll shrink when we're bigger than target
        """
        total = l = 0
        size = float('inf')

        for r in range(len(nums)):
            total += nums[r]

            while total >= target:
                size = min(size, r - l + 1)

                total -= nums[l]
                l += 1

        return size if size != float('inf') else 0
