from linked_list import LinkedList


class Task:
    def __init__(self, name):
        self.name = name
        self.complete = "incomplete"


class ToDoList:
    def __init__(self, list_name="My Tasks"):
        self.list_name = list_name
        self.tasks = LinkedList()

    # Add new task
    def add_task(self, task):
        new_task = Task(task)
        self.tasks.append(new_task)
        print(f'New task added: "{task}"')

    # Complete task at "index"
    def complete_task(self, index):
        task = self.tasks.get_at_index(index - 1)
        task.complete = "complete"

    # Remove task at "index"
    def remove_task(self, index):
        self.tasks.delete(index - 1)

    # Iterate list and print tasks
    def view_all_tasks(self):
        head = self.tasks.head
        counter = 1
        while head:
            print(f"{counter} - {head.data.name} [{head.data.complete}]")
            counter += 1
            head = head.next

    # Iterate list, if incomplete print tasks
    def view_incomplete_tasks(self):
        head = self.tasks.head
        counter = 1
        while head:
            if head.data.complete == "incomplete":
                print(f"{counter} - {head.data.name} [{head.data.complete}]")
            counter += 1
            head = head.next

    # Get list size and return
    def get_task_count(self):
        return self.tasks.size

    # Iterate list, counttasks, return percentage
    def get_completion_stats(self):
        head = self.tasks.head

        completed = 0
        incomplete = 0

        while head:
            if head.data.complete == "complete":
                completed += 1
            elif head.data.complete == "incomplete":
                incomplete += 1
            head = head.next

        total = completed + incomplete
        return (completed / total) * 100


## TEST CASE ##
def test_todo_list():
    """Test function to verify ToDoList functionality"""
    print("=== Testing To-Do List Implementation ===\n")

    # Create a new to-do list
    todo = ToDoList("School Tasks")

    # Test adding tasks
    print("1. Adding tasks...")
    todo.add_task("Study for math exam")
    todo.add_task("Write history essay")
    todo.add_task("Submit science project")
    todo.add_task("Read chapter 5")

    # Test viewing all tasks
    print("\n2. Viewing all tasks:")
    todo.view_all_tasks()

    # Test completing tasks
    print("\n3. Completing some tasks...")
    todo.complete_task(2)  # Complete second task
    todo.complete_task(4)  # Complete fourth task

    # Test viewing after completion
    print("\n4. Viewing tasks after completion:")
    todo.view_all_tasks()

    # Test removing tasks
    print("\n5. Removing a task...")
    todo.remove_task(3)  # Remove third task
    todo.view_all_tasks()

    # Test Completion stast
    percent_complete = todo.get_completion_stats()
    print(f"\nTasks Completed: {percent_complete:.2f}%")

    # Test total task count
    print(f"\nTotal Tasks Remaining: {todo.get_task_count()}")

    # Test viewing incomplete tasks
    print("\nIncomplete Tasks:")
    todo.view_incomplete_tasks()

    # Test edge cases
    # print("\n6. Testing edge cases...")
    # print("Trying to complete task at invalid position:")
    # result = todo.complete_task(10)  # Position that doesn't exist
    # print(f"Result: {result}")
    #
    # print("Trying to remove task at invalid position:")
    # result = todo.remove_task(0)  # Invalid position (should be 1-indexed)
    # print(f"Result: {result}")

    print("\n=== Test completed! ===")


# Run the test
test_todo_list()
