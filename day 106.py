class Solution:
    def buildTree(self, inorder, postorder):
        if not inorder:
            return None

        root_val = postorder.pop()
        root = TreeNode(root_val)

        i = inorder.index(root_val)

        root.right = self.buildTree(inorder[i+1:], postorder)
        root.left = self.buildTree(inorder[:i], postorder)

        return root