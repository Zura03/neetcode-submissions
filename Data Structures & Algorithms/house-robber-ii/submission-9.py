class Solution:
    def rob(self, nums: List[int]) -> int:
        
        if len(nums) == 1:
            return nums[0]
            
        def helper(numsArr):
            rob1, rob2 = 0, 0

            # [0, 0, nums]
            for n in numsArr:
                temp = max(rob1 + n, rob2)
                rob1 = rob2
                rob2 = temp

            return rob2

        n = len(nums)
        return max(helper(nums[: n - 1]), helper(nums[1: n]))