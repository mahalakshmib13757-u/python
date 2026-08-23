
NAME :MAHALAKSHMI B, USN : KUB24EEE015, DATE : 23-8-26
from collections import deque

tasks = deque()


def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added.")
    
    
def execute_task():
    
    if not tasks:
        print("No tasks available.")
    else:
        task = tasks.popleft()
        print("Executing:", task)
        
        
def view_tasks():
    
    if not tasks:
        print("no tasks.")
        
    else:
        print("Pending Tasks:")
        for task in tasks:
            print("-",task)
while True:
    print("\n--- TASK SCHEDULER---")
    print("1.add Task")
    print("2.execute Task")
    print("3.view Task")
    print("4. exit")

    choice = input("enter choice")

    if choice == "1":
        add_task()

    elif choice == "2":
        execute_task()
    elif choice =="3":
        view_tasks()
    elif choice =="4":
        break