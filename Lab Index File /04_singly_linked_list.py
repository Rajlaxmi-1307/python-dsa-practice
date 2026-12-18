# Singly Linked List - Menu Driven Program

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class SinglyLinkedList:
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

        print("Node inserted successfully")

    # Insert at beginning
    def insert(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

        print("Node inserted at beginning")

    # Delete a node by value
    def delete(self, value):
        current = self.head

        if current is None:
            print("List is empty")
            return

        if current.data == value:
            self.head = current.next
            print("Node deleted")
            return

        while current.next:
            if current.next.data == value:
                current.next = current.next.next
                print("Node deleted")
                return

            current = current.next

        print("Element not found")

    # Search for a value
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

    # Display linked list
    def display(self):
        current = self.head

        if current is None:
            print("List is empty")
            return

        while current:
            print(current.data, end=" -> ")
            current = current.next

        print("None")


# Main program
ll = SinglyLinkedList()

while True:
    print("\n--- Singly Linked List ---")
    print("1. Create Node")
    print("2. Insert at Beginning")
    print("3. Delete Node")
    print("4. Search Node")
    print("5. Display List")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        ll.create(value)

    elif choice == 2:
        value = int(input("Enter value: "))
        ll.insert(value)

    elif choice == 3:
        value = int(input("Enter value to delete: "))
        ll.delete(value)

    elif choice == 4:
        value = int(input("Enter value to search: "))
        ll.search(value)

    elif choice == 5:
        ll.display()

    elif choice == 6:
        print("Program terminated")
        break

    else:
        print("Invalid choice")
