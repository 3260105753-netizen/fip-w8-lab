"""W11 任务1：公司组织架构树（多叉树）"""


class TreeNode:
    def __init__(self, val):
        self.val = val
        self.children = []


def build_org():
    """按任务单描述搭出组织结构。"""
    ceo = TreeNode("CEO")

    cto = TreeNode("CTO")
    cfo = TreeNode("CFO")
    ceo.children += [cto, cfo]

    front = TreeNode("前端组")
    backend = TreeNode("后端组")
    ai = TreeNode("AI组")
    cto.children += [front, backend, ai]

    front.children += [TreeNode("页面1组"), TreeNode("页面2组")]
    backend.children += [TreeNode("API组"), TreeNode("数据库组")]

    cfo.children += [TreeNode("会计组"), TreeNode("审计组")]
    return ceo


def show(node, level=0):
    """缩进打印整棵树。"""
    print("  " * level + node.val)
    for c in node.children:
        show(c, level + 1)


def depth_of(root, target):
    """返回 target 的深度（根结点深度 = 0），找不到返回 None。"""
    if root.val == target:
        return 0
    for c in root.children:
        d = depth_of(c, target)
        if d is not None:
            return d + 1
    return None


def height(node):
    """树高 = 最深的叶子到根经过的边数（单结点为 0）。"""
    if not node.children:
        return 0
    return 1 + max(height(c) for c in node.children)


if __name__ == "__main__":
    ceo = build_org()
    print("组织结构：")
    show(ceo)

    print("\n深度（根 = 0）：")
    for name in ["CTO", "CFO", "前端组", "后端组", "AI组", "页面1组", "API组", "数据库组", "会计组"]:
        print(f"  {name:<8} 深度 {depth_of(ceo, name)}")

    print(f"\nAPI组深度 = {depth_of(ceo, 'API组')}")
    print(f"AI组深度  = {depth_of(ceo, 'AI组')}")
    print(f"整棵树高度 = {height(ceo)}（共 {height(ceo) + 1} 层）")
