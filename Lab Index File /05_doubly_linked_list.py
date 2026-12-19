# Doubly Linked List - Menu Driven Program

class Node:
    def __init__(self, data):
        self.data = data
        self.prev = None
        self.next = None


class DoublyLinkedList:
    def __init__(self):
        self.head = None

    # Create / Insert node at end
    def create(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head

            while current.next:
                current = current.next

            current.next = new_node
            new_node.prev = current

        print("Node created successfully")

    # Insert node at beginning
    def insert(self, data):
        new_node = Node(data)

        if self.head is not None:
            new_node.next = self.head
            self.head.prev = new_node

        self.head = new_node
        print("Node inserted successfully")

    # Delete node by value
    def delete(self, value):
        current = self.head

        while current:
            if current.data == value:

                if current.prev:
                    current.prev.next = current.next
                else:
                    self.head = current.next

                if current.next:
                    current.next.prev = current.prev

                print("Node deleted successfully")
                return

            current = current.next

        print("Element not found")

    # Search node
    def search(self, value):
        current = self.head
        position = 1

        while current:
            if current.data == value:
                print("Element found at position", position)
                return

            current = current.next
            position += 1

        print("Element not found")

    # Display list
    def display(self):
        current = self.head

        if current is None:
            print("List is empty")
            return

        while current:
            print(current.data, end=" <-> ")
            current = current.next

        print("None")


# Main program
dll = DoublyLinkedList()

while True:
    print("\n--- Doubly Linked List ---")
    print("1. Create Node")
    print("2. Insert at Beginning")
    print("3. Delete Node")
    print("4. Search Node")
    print("5. Display List")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        dll.create(value)

    elif choice == 2:
        value = int(input("Enter value: "))
        dll.insert(value)

    elif choice == 3:
        value = int(input("Enter value to delete: "))
        dll.delete(value)

    elif choice == 4:
        value = int(input("Enter value to search: "))
        dll.search(value)

    elif choice == 5:
        dll.display()

    elif choice == 6:
        print("Program terminated")
        break

    else:
        print("Invalid choice")
