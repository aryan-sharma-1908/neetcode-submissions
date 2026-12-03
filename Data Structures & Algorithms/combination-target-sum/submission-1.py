class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        combo = []
        def recursion(i,total):
            if total == target:
                res.append(combo[:])
                return
            if i == len(nums) or total > target:
                return 
            combo.append(nums[i])
            recursion(i,total+nums[i])
            combo.pop()
            recursion(i+1,total)
        recursion(0,0)

        return res