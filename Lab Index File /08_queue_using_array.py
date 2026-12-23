# Queue Implementation Using Array

queue = []

# Insert element
def enqueue(value):
    queue.append(value)
    print(value, "inserted into queue")

# Remove element
def dequeue():
    if len(queue) == 0:
        print("Queue Underflow")
    else:
        print("Deleted element:", queue.pop(0))

# Display queue
def display():
    print("Queue:", queue)


while True:
    print("\n--- Queue Using Array ---")
    print("1. Enqueue")
    print("2. Dequeue")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        enqueue(value)

    elif choice == 2:
        dequeue()

    elif choice == 3:
        display()

    elif choice == 4:
        break

    else:
        print("Invalid choice")
