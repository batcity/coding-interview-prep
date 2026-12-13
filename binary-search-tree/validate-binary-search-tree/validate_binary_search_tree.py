# https://leetcode.com/problems/validate-binary-search-tree/?envType=study-plan-v2&envId=top-interview-150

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
        # print(outputArr)

        # for num in outputArr:


        return False

    def inOrderTraversal(self, root: TreeNode, outputArr):

        if root == None: return
        self.inOrderTraversal(root.left, outputArr)
        outputArr.append(root.val)
        self.inOrderTraversal(root.right, outputArr)
