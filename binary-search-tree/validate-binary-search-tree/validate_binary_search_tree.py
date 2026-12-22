# https://leetcode.com/problems/validate-binary-search-tree/?envType=study-plan-v2&envId=top-interview-150

## TODO: use range-bound recursion to optimize this, perhaps look at your java solution as well

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: TreeNode | None) -> bool:
        
        if root == None: return True
        
        outputArr = []
        self.inOrderTraversal(root, outputArr)

        prev = -2 ** 32
        curr = 0

        for num in outputArr:
            curr = num
            if prev >= curr: return False
            prev = curr

        return True

    def inOrderTraversal(self, root: TreeNode, outputArr):

        if root == None: return
        self.inOrderTraversal(root.left, outputArr)
        outputArr.append(root.val)
        self.inOrderTraversal(root.right, outputArr)
