# Stack Implementation Using Array (Python List)

stack = []

def push(value):
    stack.append(value)
    print(value, "inserted into stack")

def pop():
    if len(stack) == 0:
        print("Stack Underflow")
    else:
        print("Deleted element:", stack.pop())

def display():
    if len(stack) == 0:
        print("Stack is empty")
    else:
        print("Stack:", stack)


while True:
    print("\n--- Stack Using Array ---")
    print("1. Push")
    print("2. Pop")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter choice: "))

    if choice == 1:
        value = int(input("Enter value: "))
        push(value)

    elif choice == 2:
        pop()

    elif choice == 3:
        display()

    elif choice == 4:
        break

    else:
        print("Invalid choice")
