class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        combo = []
        def recursion(i):
            s = sum(combo)
            if s == target and combo not in res:
                
                res.append(combo[:])
            if i == len(nums):
                return 
            if s < target:
                combo.append(nums[i])
                recursion(i)
                combo.pop()

            recursion(i+1)
        recursion(0)

        return res