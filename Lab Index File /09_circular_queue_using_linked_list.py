# Circular Queue Using Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class CircularQueue:
    def __init__(self):
        self.front = None
        self.rear = None

    # Insert element
    def enqueue(self, value):
        new_node = Node(value)

        if self.front is None:
            self.front = self.rear = new_node
            new_node.next = new_node
        else:
            new_node.next = self.front
            self.rear.next = new_node
            self.rear = new_node

        print(value, "inserted")

    # Delete element
    def dequeue(self):
        if self.front is None:
            print("Queue is Empty")
            return

        value = self.front.data
        print("Deleted element:", value)

        if self.front == self.rear:
            self.front = self.rear = None
        else:
            self.front = self.front.next
            self.rear.next = self.front

    # Display queue
    def display(self):
        if self.front is None:
            print("Queue is Empty")
            return

        current = self.front

        print("Queue:", end=" ")

        while True:
            print(current.data, end=" ")
            current = current.next

            if current == self.front:
                break

        print()


# Main program
cq = CircularQueue()

while True:
    print("\n1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        cq.enqueue(value)

    elif choice == 2:
        cq.dequeue()

    elif choice == 3:
        cq.display()

    elif choice == 4:
        break

    else:
        print("Invalid choice")
