TODO_FILE = "tasks.txt"

def load_tasks():
	try:
		with open(TODO_FILE, "r") as file:
			return [line.strip() for line in file.readlines()]
	except FileNotFoundError:
		return []

def save_tasks(tasks):
	with open(TODO_FILE, "w") as file:
		for task in tasks:
			file.write(task + "\n")

def view_tasks(tasks):
	if not tasks:
		print("No tasks found.")
	else:
		print("\nYour To-Do List:")
		for i, task in enumerate(tasks, 1):
			print(f"{i}. {task}")
	print()

def add_task(tasks):
	task = input("Enter a new task: ")
	tasks.append(task)
	save_tasks(tasks)
	print("Task added.\n")

def remove_task(tasks):
	view_tasks(tasks)
	try:
		index = int(input("Enter the number of the task to remove: ")) - 1 
		if 0 <= index < len(tasks):
			removed = tasks.pop(index)
			save_tasks(tasks)
			print(f"Removed: {removed}\n")
		else:
			print("Invalid task number.\n")
	except ValueError:
		print("Please enter a valid number.\n")

def main():
	tasks = load_tasks()
	while True:
		print("1. View Tasks\n2. Add Task\n3. Remove Task\n4. Exit")
		choice = input("Choose an option: ")

		if choice == "1":
			view_tasks(tasks)
		elif choice == "2":
			add_task(tasks)
		elif choice == "3":
			remove_task(tasks)
		elif choice == "4":
			print("Goodbye!")
			break
		else:
			print("Invalid choice. please try again.\n")

if __name__ == "__main__":
	main()