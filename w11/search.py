"""W11 项目 A：BST 构建与查找"""


class TreeNode:
    def __init__(self, val=0):
        self.val = val
        self.left = None
        self.right = None


def bst_insert(root, val):
    if root is None:
        return TreeNode(val)
    if val < root.val:
        root.left = bst_insert(root.left, val)
    elif val > root.val:
        root.right = bst_insert(root.right, val)
    return root


def search(root, val):
    """找到返回结点，找不到返回 None。"""
    if root is None:              # Base Case：没找到
        return None
    if root.val == val:           # 找到了
        return root
    if val < root.val:            # 比根小，去左边
        return search(root.left, val)
    return search(root.right, val)  # 比根大，去右边


def search_path(root, val, path=None):
    """返回 (是否找到, 经过的结点列表)。"""
    if path is None:
        path = []
    path.append(root.val)
    if root.val == val:
        return True, path
    if val < root.val and root.left is not None:
        return search_path(root.left, val, path)
    if val > root.val and root.right is not None:
        return search_path(root.right, val, path)
    return False, path            # 该走的方向已经是空，说明不存在


def inorder(node):
    if node is None:
        return
    inorder(node.left)
    print(node.val, end=" ")
    inorder(node.right)


def count_node(node):
    """变式任务：总结点数 = 1 + 左子树 + 右子树"""
    if node is None:
        return 0
    return 1 + count_node(node.left) + count_node(node.right)


def count_leaf(node):
    """变式任务：叶子结点数"""
    if node is None:
        return 0
    if node.left is None and node.right is None:
        return 1
    return count_leaf(node.left) + count_leaf(node.right)


def show(node, level=0):
    """逆时针旋转打印（右边在上），方便核对手工画的树。"""
    if node is None:
        return
    show(node.right, level + 1)
    print("    " * level + str(node.val))
    show(node.left, level + 1)


if __name__ == "__main__":
    root = None
    for x in [50, 30, 70, 20, 40, 60, 80]:
        root = bst_insert(root, x)

    print("BST 结构（右边在上）：")
    show(root)

    print("\n查找路径：")
    for v in (40, 65, 80):
        found, path = search_path(root, v)
        arrow = " → ".join(map(str, path))
        print(f"  查找 {v}: {arrow}  → {'找到' if found else '未找到'}")

    print("\n中序遍历：", end="")
    inorder(root)
    print("  （升序即为 BST）")

    print(f"\n总结点数 = {count_node(root)}，叶子结点数 = {count_leaf(root)}")
