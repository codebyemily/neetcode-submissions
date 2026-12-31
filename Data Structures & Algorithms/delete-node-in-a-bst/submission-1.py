# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def deleteNode(self, root: Optional[TreeNode], key: int) -> Optional[TreeNode]:
        curr = root
        parent = None

        if not root:
            return None 

        while curr:
            if key > curr.val: 
                parent = curr
                curr = curr.right
            elif key < curr.val:
                parent = curr
                curr = curr.left
            else: # delete
                # 2 children
                if curr.left and curr.right:
                    # find the smallest successor 
                    sp = curr
                    successor = curr.right

                    while successor and successor.left:
                        sp = successor
                        successor = successor.left

                    curr.val = successor.val 


                    # is the successor the left or right child?
                    if sp.left == successor:
                        sp.left = successor.right
                    else: 
                        sp.right = successor.right


                # one or no children
                else: 
                    if curr.left:
                        child = curr.left
                    else:
                        child = curr.right
                    
                    if not parent:
                        return child 

                    if parent.left == curr:
                        parent.left = child
                    else: 
                        parent.right = child
                return root

        return root
                