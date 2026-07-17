# =====================================================================
# MODEL: Data Logic (The In-Memory Database)
# =====================================================================

# Primitive storage container simulating a database table
my_tasks = []  #


def add_task(task_name):
    """
    Appends a new task dictionary to the list.
    Emulates an 'INSERT INTO' SQL operation.
    """
    # Auto-incrementing ID based on current list length
    next_id = len(my_tasks) + 1
    
    new_task = {
        "id": next_id,
        "task": task_name
    }
    
    # Amortized O(1) insertion in the Heap
    my_tasks.append(new_task)  #
    return new_task


def get_all_tasks():
    """
    Returns the list of tasks.
    Emulates a 'SELECT *' SQL operation.
    """
    return my_tasks


# =====================================================================
# VIEW: User Interface (Console Display & Interactions)
# =====================================================================

def display_menu():
    """Prints the command-line interface menu."""
    print("\n" + "=" * 40)
    print("      DECODELABS TO-DO SYSTEM v1.0      ")
    print("=" * 40)
    print("1. Add a New Task")
    print("2. View All Tasks")
    print("3. Exit System")
    print("-" * 40)


def view_tasks_ui():
    """Displays stored tasks using a professional Iterator Protocol."""
    tasks = get_all_tasks()
    
    if not tasks:
        print("\n[INFO] Your database is empty. No tasks found.")
        return

    print("\n--- CURRENT TASK REGISTRY ---")
    # Professional Polish: Utilizing enumerate() for clean index tracking
    for index, task in enumerate(tasks, start=1):  #
        print(f"[{index}] ID: {task['id']} | Task: {task['task']}")
    print("-" * 29)


def add_task_ui():
    """Handles terminal input and bridges it to the Data Model."""
    task_name = input("\nEnter task description: ").strip()
    if task_name:
        saved_task = add_task(task_name)
        print(f"\n[SUCCESS] Saved: ID {saved_task['id']} -> '{saved_task['task']}'")
    else:
        print("\n[ERROR] Task description cannot be empty!")

# =====================================================================
# CONTROLLER: Application Lifecycle
# =====================================================================

def main():
    """Main application loop managing program state."""
    while True:
        display_menu()
        choice = input("Enter choice (1-3): ").strip()

        if choice == "1":
            add_task_ui()
        elif choice == "2":
            view_tasks_ui()
        elif choice == "3":
            print("\nShutting down backend memory engine. Goodbye!")
            break
        else:
            print("\n[INVALID] Please select a valid option (1, 2, or 3).")


if __name__ == "__main__":  #[cite: 1]
    main()