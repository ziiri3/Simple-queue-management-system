queue = []

def add_to_queue():
    name = input("Enter customer name: ")
    queue.append(name)
    print("Customer added to queue")

def serve_queue():
    if not queue:
        print("Queue is empty")
    else:
        served = queue.pop(0)
        print("Serving:", served)

def view_queue():
    if not queue:
        print("Queue is empty")
    else:
        print("Current Queue:")
        for person in queue:
            print(person)

def main():
    while True:
        print("1. Add to Queue")
        print("2. Serve Customer")
        print("3. View Queue")
        print("4. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            add_to_queue()
        elif choice == "2":
            serve_queue()
        elif choice == "3":
            view_queue()
        elif choice == "4":
            break
        else:
            print("Invalid option")

main()
