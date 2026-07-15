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