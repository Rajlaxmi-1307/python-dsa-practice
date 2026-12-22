# Stack Implementation Using Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class Stack:
    def __init__(self):
        self.top = None

    # Push operation
    def push(self, value):
        new_node = Node(value)
        new_node.next = self.top
        self.top = new_node
        print(value, "inserted into stack")

    # Pop operation
    def pop(self):
        if self.top is None:
            print("Stack Underflow")
        else:
            print("Deleted element:", self.top.data)
            self.top = self.top.next

    # Display stack
    def display(self):
        current = self.top

        if current is None:
            print("Stack is empty")
            return

        print("Stack:", end=" ")

        while current:
            print(current.data, end=" ")
            current = current.next

        print()


# Main program
s = Stack()

while True:
    print("\n1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        s.push(value)

    elif choice == 2:
        s.pop()

    elif choice == 3:
        s.display()

    elif choice == 4:
        break

    else:
        print("Invalid choice")
