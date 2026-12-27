# Binary Search Tree - Insert, Delete and Search

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BST:

    # Insert a node
    def insert(self, root, value):
        if root is None:
            return Node(value)

        if value < root.data:
            root.left = self.insert(root.left, value)

        elif value > root.data:
            root.right = self.insert(root.right, value)

        return root

    # Search a node
    def search(self, root, value):
        if root is None:
            return False

        if root.data == value:
            return True

        if value < root.data:
            return self.search(root.left, value)

        return self.search(root.right, value)

    # Find minimum value node
    def minimum(self, root):
        current = root

        while current.left:
            current = current.left

        return current

    # Delete a node
    def delete(self, root, value):
        if root is None:
            return None

        if value < root.data:
            root.left = self.delete(root.left, value)

        elif value > root.data:
            root.right = self.delete(root.right, value)

        else:
            # Case 1: No left child
            if root.left is None:
                return root.right

            # Case 2: No right child
            if root.right is None:
                return root.left

            # Case 3: Two children
            successor = self.minimum(root.right)
            root.data = successor.data
            root.right = self.delete(
                root.right, successor.data
            )

        return root

    # Inorder traversal
    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)


# Main program
tree = BST()
root = None

while True:
    print("\n\n--- Binary Search Tree ---")
    print("1. Insert")
    print("2. Delete")
    print("3. Search")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        root = tree.insert(root, value)
        print("Node inserted")

    elif choice == 2:
        value = int(input("Enter value: "))
        if tree.search(root, value):
            root = tree.delete(root, value)
            print("Node deleted")
        else:
            print("Element not found")

    elif choice == 3:
        value = int(input("Enter value: "))

        if tree.search(root, value):
            print("Element found")
        else:
            print("Element not found")

    elif choice == 4:
        print("Inorder Traversal:")
        tree.inorder(root)

    elif choice == 5:
        break

    else:
        print("Invalid choice")
