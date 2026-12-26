class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mini, maxi = 1, 1
        res = max(nums)

        for n in nums:
            if n != 0:
                tmp = maxi * n
                maxi = max(n, mini * n, maxi * n)
                mini = min(n, mini * n, tmp)
                res = max(res, mini, maxi)
            else:
                mini, maxi = 1, 1
        
        return res