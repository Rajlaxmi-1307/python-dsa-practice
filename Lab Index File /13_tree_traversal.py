# Tree Traversal Program

# Create Node class
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# Inorder Traversal
def inorder(root):

    if root is not None:

        inorder(root.left)

        print(root.data, end=" ")

        inorder(root.right)


# Preorder Traversal
def preorder(root):

    if root is not None:

        print(root.data, end=" ")

        preorder(root.left)

        preorder(root.right)


# Postorder Traversal
def postorder(root):

    if root is not None:

        postorder(root.left)

        postorder(root.right)

        print(root.data, end=" ")


# Create Binary Tree
root = Node(10)

root.left = Node(20)
root.right = Node(30)

root.left.left = Node(40)
root.left.right = Node(50)

# Display traversals
print("Inorder Traversal:")
inorder(root)

print("\nPreorder Traversal:")
preorder(root)

print("\nPostorder Traversal:")
postorder(root)
