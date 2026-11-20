# https://leetcode.com/problems/binary-tree-right-side-view/?envType=study-plan-v2&envId=top-interview-150
# Time complexity: O(N) where N is the number of nodes in the tree
# Space complexity: O(W) where W is the width of the tree

from collections import deque

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def rightSideView(self, root: TreeNode | None) -> list[int]:
        return self.levelOrderTraversal(root)

    def levelOrderTraversal(self, root: TreeNode):

        if(root == None): return []
        outputArr: list[int] = []
        tempQueue = deque()
        tempQueue.append(root)

        while(len(tempQueue) > 0):

            currLevelSize = len(tempQueue)

            while(currLevelSize > 0):

                curr = tempQueue.popleft()

                if curr.left: 
                    left = curr.left
                    tempQueue.append(left)
                if curr.right:
                    right = curr.right
                    tempQueue.append(right)

                currLevelSize = currLevelSize - 1
                if currLevelSize == 0: outputArr.append(curr.val)

        return outputArr
