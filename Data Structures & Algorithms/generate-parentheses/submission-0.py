class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res,combo = [],[]

        def dfs(opened,closed):        
            if closed == opened == n:
                res.append("".join(combo))
                return

            if opened < n:
                combo.append('(')
                dfs(opened+1,closed)
                combo.pop()

            if closed < opened:
                combo.append(')')
                dfs(opened,closed+1)
                combo.pop()
        dfs(0,0)
        return res
