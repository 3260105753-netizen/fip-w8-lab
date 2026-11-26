"""W11 任务3：前序遍历（根 → 左 → 右）"""


class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None


def build_tree():
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    root.left.left = TreeNode(3)
    root.left.right = TreeNode(7)
    root.right.left = TreeNode(12)
    root.right.right = TreeNode(20)
    return root


def preorder(node):
    if node is None:          # Base Case
        return
    print(node.val, end=" ")  # 访问自己
    preorder(node.left)       # 递归左子树
    preorder(node.right)      # 递归右子树


if __name__ == "__main__":
    preorder(build_tree())
    print()
