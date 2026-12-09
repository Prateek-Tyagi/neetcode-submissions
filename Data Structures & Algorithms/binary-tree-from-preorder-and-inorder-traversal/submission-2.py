# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        inorder_map = {
            value: index for index, value in enumerate(inorder)
        }
        preorder_index = 0

        def dfs(left, right):
            nonlocal preorder_index

            if left > right:
                return None
            # pick the root from preorder
            root_value = preorder[preorder_index]
            preorder_index += 1
            
            root = TreeNode(root_value)
            # find the root value in inorder map
            #left of this value is left subtree and right of this value is right subtree
            mid = inorder_map[root_value]

            root.left = dfs(left, mid-1)
            root.right = dfs(mid+1, right)

            return root
        return dfs(0, len(inorder)-1)