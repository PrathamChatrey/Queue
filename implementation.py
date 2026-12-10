# Implementation of Queue using Python

queue = []

# Function to insert an element into queue
def enqueue():
    element = int(input("Enter the element: "))
    queue.append(element)
    print(element, "inserted into queue")

# Function to delete an element from queue
def dequeue():
    if len(queue) == 0:
        print("Queue is Empty")
    else:
        removed = queue.pop(0)
        print("Deleted element:", removed)

# Function to display queue
def display():
    if len(queue) == 0:
        print("Queue is Empty")
    else:
        print("Queue elements:", queue)

# Main program
while True:
    print("\n--- Queue Operations ---")
    print("1. Enqueue (Insert)")
    print("2. Dequeue (Delete)")
    print("3. Display")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        enqueue()

    elif choice == 2:
        dequeue()

    elif choice == 3:
        display()

    elif choice == 4:
        print("Exiting Program")
        break

    else:
        print("Invalid Choice")
