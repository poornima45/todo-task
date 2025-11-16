import os

# Soft ANSI Colors (no bold)
RED = "\033[31m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
CYAN = "\033[36m"
MAGENTA = "\033[35m"
BLUE = "\033[34m"
RESET = "\033[0m"

TASKS_FILE = "tasks.txt"

# Load tasks
def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return [line.strip() for line in f.readlines()]

# Save tasks
def save_tasks(tasks):
    with open(TASKS_FILE, "w") as f:
        for task in tasks:
            f.write(task + "\n")

# Menu
def show_menu():
    print(f"\n{MAGENTA}--- To-Do List Menu ---{RESET}")
    print(f"{CYAN}1.{RESET} View Tasks")
    print(f"{CYAN}2.{RESET} Add Task")
    print(f"{CYAN}3.{RESET} Remove Task")
    print(f"{CYAN}4.{RESET} Exit")

def main():
    tasks = load_tasks()
    print(f"{YELLOW}Welcome to your clean To-Do List App!{RESET}")

    while True:
        show_menu()
        choice = input(f"{BLUE}Choose an option (1–4): {RESET}")

        if choice == "1":
            print(f"\n{GREEN}Your Tasks:{RESET}")
            if not tasks:
                print(f"{RED}No tasks available.{RESET}")
            else:
                for i, task in enumerate(tasks, start=1):
                    print(f"{CYAN}{i}.{RESET} {task}")

        elif choice == "2":
            task = input(f"{YELLOW}Enter a new task: {RESET}")
            tasks.append(task)
            save_tasks(tasks)
            print(f"{GREEN}Task added successfully!{RESET}")

        elif choice == "3":
            if not tasks:
                print(f"{RED}No tasks to remove.{RESET}")
            else:
                print(f"\n{MAGENTA}Select task to remove:{RESET}")
                for i, task in enumerate(tasks, start=1):
                    print(f"{CYAN}{i}.{RESET} {task}")

                try:
                    num = int(input(f"{BLUE}Enter task number: {RESET}"))
                    if 1 <= num <= len(tasks):
                        removed = tasks.pop(num - 1)
                        save_tasks(tasks)
                        print(f"{GREEN}Removed task: {removed}{RESET}")
                    else:
                        print(f"{RED}Invalid number.{RESET}")
                except:
                    print(f"{RED}Please enter a valid number.{RESET}")

        elif choice == "4":
            print(f"{MAGENTA}Goodbye! Have a productive day 💫{RESET}")
if __name__ == "__main__":
    main()
