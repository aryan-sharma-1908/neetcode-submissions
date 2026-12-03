class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        picked = [False] * len(nums)
        permutation = []
        res = []

        def backtrack():
            if len(permutation) == len(nums):
                res.append(permutation[:])
                return

            for i in range(len(nums)):
                if not picked[i]:
                    picked[i] = True
                    permutation.append(nums[i])
                    backtrack()
                    picked[i] = False
                    permutation.pop()

        backtrack()
        return res