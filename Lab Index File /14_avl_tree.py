# AVL Tree - Insert, Delete and Search

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.height = 1


class AVLTree:

    # Calculate height
    def height(self, root):
        if root is None:
            return 0
        return root.height

    # Calculate balance factor
    def balance(self, root):
        if root is None:
            return 0

        return self.height(root.left) - self.height(root.right)

    # Right Rotation (LL Case)
    def right_rotate(self, y):
        x = y.left
        temp = x.right

        x.right = y
        y.left = temp

        y.height = 1 + max(
            self.height(y.left),
            self.height(y.right)
        )

        x.height = 1 + max(
            self.height(x.left),
            self.height(x.right)
        )

        return x

    # Left Rotation (RR Case)
    def left_rotate(self, x):
        y = x.right
        temp = y.left

        y.left = x
        x.right = temp

        x.height = 1 + max(
            self.height(x.left),
            self.height(x.right)
        )

        y.height = 1 + max(
            self.height(y.left),
            self.height(y.right)
        )

        return y

    # Insert a node
    def insert(self, root, value):

        if root is None:
            return Node(value)

        if value < root.data:
            root.left = self.insert(root.left, value)

        elif value > root.data:
            root.right = self.insert(root.right, value)

        else:
            return root

        # Update height
        root.height = 1 + max(
            self.height(root.left),
            self.height(root.right)
        )

        # Calculate balance factor
        bf = self.balance(root)

        # LL Case
        if bf > 1 and value < root.left.data:
            return self.right_rotate(root)

        # RR Case
        if bf < -1 and value > root.right.data:
            return self.left_rotate(root)

        # LR Case
        if bf > 1 and value > root.left.data:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RL Case
        if bf < -1 and value < root.right.data:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

        return root

    # Find minimum node
    def minimum(self, root):
        current = root

        while current.left is not None:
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

            # Node with one or no child
            if root.left is None:
                return root.right

            elif root.right is None:
                return root.left

            # Node with two children
            temp = self.minimum(root.right)

            root.data = temp.data

            root.right = self.delete(
                root.right, temp.data
            )

        if root is None:
            return None

        # Update height
        root.height = 1 + max(
            self.height(root.left),
            self.height(root.right)
        )

        # Calculate balance factor
        bf = self.balance(root)

        # LL Case
        if bf > 1 and self.balance(root.left) >= 0:
            return self.right_rotate(root)

        # LR Case
        if bf > 1 and self.balance(root.left) < 0:
            root.left = self.left_rotate(root.left)
            return self.right_rotate(root)

        # RR Case
        if bf < -1 and self.balance(root.right) <= 0:
            return self.left_rotate(root)

        # RL Case
        if bf < -1 and self.balance(root.right) > 0:
            root.right = self.right_rotate(root.right)
            return self.left_rotate(root)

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

    # Display using inorder traversal
    def display(self, root):

        if root is not None:
            self.display(root.left)
            print(root.data, end=" ")
            self.display(root.right)


# Main Program
tree = AVLTree()
root = None

while True:

    print("\n\n--- AVL TREE OPERATIONS ---")
    print("1. Insert")
    print("2. Delete")
    print("3. Search")
    print("4. Display")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:

        value = int(input("Enter value to insert: "))

        if tree.search(root, value):
            print("Value already exists")
        else:
            root = tree.insert(root, value)
            print("Node inserted successfully")

    elif choice == 2:

        value = int(input("Enter value to delete: "))

        if tree.search(root, value):
            root = tree.delete(root, value)
            print("Node deleted successfully")
        else:
            print("Value not found")

    elif choice == 3:

        value = int(input("Enter value to search: "))

        if tree.search(root, value):
            print("Element found")
        else:
            print("Element not found")

    elif choice == 4:

        print("AVL Tree (Inorder Traversal):")
        tree.display(root)
        print()

    elif choice == 5:

        print("Program terminated")
        break

    else:
        print("Invalid choice")
