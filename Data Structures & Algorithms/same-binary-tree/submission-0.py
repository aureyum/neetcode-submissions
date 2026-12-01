# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        queue1 = deque([p])
        queue2 = deque([q])
        
        while queue1 and queue2:
            for _ in range(len(queue1)) :
                current1 = queue1.popleft()
                current2 = queue2.popleft()

                if current1 is None and current2 is None:
                    continue
                elif current1 is None or current2 is None or current1.val != current2.val:
                    return False
                else:
                    queue1.append(current1.left)
                    queue2.append(current2.left)
                    queue1.append(current1.right)
                    queue2.append(current2.right)

        return True