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


class Solution2:
    def maxPathSum(self, root: TreeNode | None) -> int:
        
        # 戻り値: (片道の最大値, その部分木内でのベストなパス和)
        def dfs(node) -> tuple[int, int]:
            if not node:
                return 0, -float('inf')

            left_single, left_max = dfs(node.left)
            right_single, right_max = dfs(node.right)

            left_single = max(0, left_single)
            right_single = max(0, right_single)

            # 1. 親へ渡す片道
            curr_single = node.val + max(left_single, right_single)

            # 2. この部分木における最大値（左の最大, 右の最大, 今回の山型 の3者比較）
            curr_max = max(left_max, right_max, node.val + left_single + right_single)

            return curr_single, curr_max

        _, overall_max = dfs(root)
        return overall_max


def test_max_path_sum():
    assert Solution().maxPathSum(TreeNode(1, TreeNode(2), TreeNode(3))) == 6
    assert Solution().maxPathSum(TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))) == 42
    assert Solution2().maxPathSum(TreeNode(1, TreeNode(2), TreeNode(3))) == 6
    assert Solution2().maxPathSum(TreeNode(-10, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))) == 42
