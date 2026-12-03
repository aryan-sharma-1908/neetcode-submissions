class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        combo = []
        res = []
        def dfs(i,total):
            if total == target:
                res.append(combo[:])
                return

            if i == len(candidates) or total > target:
                return 
            
            combo.append(candidates[i])
            dfs(i+1,total + candidates[i])
            combo.pop()
            j = i + 1
            while j < len(candidates) and candidates[j] == candidates[i]:
                j += 1
            dfs(j,total)

        dfs(0,0)
        return res
    
