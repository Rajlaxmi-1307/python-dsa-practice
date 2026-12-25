# Circular Queue Using Array

class CircularQueue:
    def __init__(self, size):
        self.size = size
        self.queue = [None] * size
        self.front = -1
        self.rear = -1

    # Insert element
    def enqueue(self, value):
        if (self.rear + 1) % self.size == self.front:
            print("Queue is Full")
            return

        if self.front == -1:
            self.front = 0

        self.rear = (self.rear + 1) % self.size
        self.queue[self.rear] = value

        print(value, "inserted")

    # Delete element
    def dequeue(self):
        if self.front == -1:
            print("Queue is Empty")
            return

        value = self.queue[self.front]
        self.queue[self.front] = None

        print("Deleted element:", value)

        if self.front == self.rear:
            self.front = self.rear = -1
        else:
            self.front = (self.front + 1) % self.size

    # Display queue
    def display(self):
        if self.front == -1:
            print("Queue is Empty")
            return

        print("Queue:", end=" ")

        i = self.front

        while True:
            print(self.queue[i], end=" ")
            if i == self.rear:
                break
            i = (i + 1) % self.size

        print()


# Main program
cq = CircularQueue(3)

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
