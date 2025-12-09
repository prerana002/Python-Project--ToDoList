from todo import ToDoList

def main():
    todo = ToDoList()

    while True:
        print("=== TO-DO LIST MENU ===")
        print("1. Add Task")
        print("2. Show Tasks")
        print("3. Complete Task")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            title = input("Enter task name: ")
            todo.add_task(title)

        elif choice == "2":
            todo.show_tasks()

        elif choice == "3":
            todo.show_tasks()
            num = int(input("Enter task number to mark complete: ")) - 1
            todo.complete_task(num)

        elif choice == "4":
            todo.show_tasks()
            num = int(input("Enter task number to delete: ")) - 1
            todo.delete_task(num)

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()
