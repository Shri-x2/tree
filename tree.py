class Tree:
    def __init__(self, root):
        self.root = root
        self.left = None
        self.right = None
def in_order_traversal(root):
    if root.left:
        in_order_traversal(root.left)
    print(root.root, end=" ")
    if root.right:
        in_order_traversal(root.right)

def pre_order_traversal(root):
    print(root.root, end=" ")
    if root.left:
        pre_order_traversal(root.left)
    if root.right:
        pre_order_traversal(root.right)

def post_order_traversal(root):
    if root.left:
        post_order_traversal(root.left)
    if root.right:
        post_order_traversal(root.right)
    print(root.root, end=" ")
root = Tree(10)
root.left = Tree(5)
root.right = Tree(15)
root.left.left = Tree(3)
root.left.right = Tree(7)
root.right.left = Tree(12)
root.right.right = Tree(18)
in_order_traversal(root)
print("\n")
pre_order_traversal(root)
print("\n")
post_order_traversal(root)