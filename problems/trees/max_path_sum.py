# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        def _max_path_sum(root):
            if not root:
                return 0

            left_max = max(0, _max_path_sum(root.left))
            right_max = max(0, _max_path_sum(root.right))
            current_sum = root.val + left_max + right_max
            self.max_sum = max(self.max_sum, current_sum)
            return root.val + max(left_max, right_max)

        self.max_sum = -float('inf')
        _max_path_sum(root)
        return int(self.max_sum)

def test_max_path_sum():
    assert Solution().maxPathSum(TreeNode(1, TreeNode(2), TreeNode(3))) == 6
    assert Solution().maxPathSum(TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))) == 42
