# Circular Linked List - Menu Driven Program

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularLinkedList:
    def __init__(self):
        self.head = None

    # Create / Insert at end
    def create(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            current = self.head

            while current.next != self.head:
                current = current.next

            current.next = new_node
            new_node.next = self.head

        print("Node created successfully")

    # Insert at beginning
    def insert(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            current = self.head

            while current.next != self.head:
                current = current.next

            new_node.next = self.head
            current.next = new_node
            self.head = new_node

        print("Node inserted successfully")

    # Delete by value
    def delete(self, value):
        if self.head is None:
            print("List is empty")
            return

        current = self.head
        previous = None

        while True:
            if current.data == value:
                if previous is None:
                    if current.next == self.head:
                        self.head = None
                    else:
                        last = self.head

                        while last.next != self.head:
                            last = last.next

                        self.head = current.next
                        last.next = self.head
                else:
                    previous.next = current.next

                print("Node deleted successfully")
                return

            previous = current
            current = current.next

            if current == self.head:
                break

        print("Element not found")

    # Search element
    def search(self, value):
        if self.head is None:
            print("List is empty")
            return

        current = self.head
        position = 1

        while True:
            if current.data == value:
                print("Element found at position", position)
                return

            current = current.next
            position += 1

            if current == self.head:
                break

        print("Element not found")

    # Display list
    def display(self):
        if self.head is None:
            print("List is empty")
            return

        current = self.head

        while True:
            print(current.data, end=" -> ")
            current = current.next

            if current == self.head:
                break

        print("(Back to Head)")


# Main program
cll = CircularLinkedList()

while True:
    print("\n--- Circular Linked List ---")
    print("1. Create Node")
    print("2. Insert at Beginning")
    print("3. Delete Node")
    print("4. Search Node")
    print("5. Display List")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        cll.create(value)

    elif choice == 2:
        value = int(input("Enter value: "))
        cll.insert(value)

    elif choice == 3:
        value = int(input("Enter value to delete: "))
        cll.delete(value)

    elif choice == 4:
        value = int(input("Enter value to search: "))
        cll.search(value)

    elif choice == 5:
        cll.display()

    elif choice == 6:
        print("Program terminated")
        break

    else:
        print("Invalid choice")
