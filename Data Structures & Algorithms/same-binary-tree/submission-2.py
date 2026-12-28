# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        ##### recursive dfs #####
        # if not p and not q:
        #     return True

        # if not p or not q or p.val != q.val:
        #     return False

        # return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)

        ##### iterative dfs #####
        # stack = [[p, q]]

        # while stack:
        #     nodeP, nodeQ = stack.pop()

        #     if not nodeP and not nodeQ:
        #         continue
        #     if not nodeP or not nodeQ or nodeP.val != nodeQ.val:
        #         return False

        #     stack.append([nodeP.right, nodeQ.right])
        #     stack.append([nodeP.left, nodeQ.left])

        # return True

        ##### bfs #####
        q1, q2 = deque([p]), deque([q])

        while q1 and q2:
            for i in range(len(q1)):
                nodeP, nodeQ = q1.popleft(), q2.popleft()

                if not nodeP and not nodeQ:
                    continue
                if not nodeP or not nodeQ or nodeP.val != nodeQ.val:
                    return False

                q1.append(nodeP.left)
                q1.append(nodeP.right)
                q2.append(nodeQ.left)
                q2.append(nodeQ.right)

        return True
