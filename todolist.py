# Simple To-Do List Manager

if __name__ == "__main__":
    while True:
        print("\nTo-Do List Menu:")
        print("1. Add task")
        print("2. Remove task")
        print("3. View tasks")
        print("4. Exit")

        choice = input("Choose an option (1-4): ")

        if choice == "1":
            task = input("Enter a task: ")
            # Add task to list
        elif choice == "2":
            task = input("Enter the task to remove: ")
            # Remove task from list
        elif choice == "3":
            # Print tasks
            pass
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice.")
