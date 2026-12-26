class Solution:
    def maxPathSum(self, root):
        self.max_sum = float('-inf')

        def dfs(node):
            if node is None:
                return 0

            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            current = node.val + left + right

            self.max_sum = max(self.max_sum, current)
            
            return node.val + max(left, right)

        dfs(root)
        return self.max_sum