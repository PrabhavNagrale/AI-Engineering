# # this is checklist program to check daily tasks
# tasks = ["gym", "code", "journal", "create", "meal"]
# count = 0
# for task in tasks:
#     print(task)
#     a = input("Did you do it? Reply y for yes or n for no: ")
#     if a == "y":
#         count += 1
   

# print(count)
# print (f"you have completed {count/len(tasks)*100:.2f} percent of tasks today")

# this was a no ai used draft of checklist program to check daily tasks. Now we will use AI

# from asyncio import tasks


# def asking(task):
#     ans = input(f"Did you do {task}? Reply yes or no: ")
#     if ans == "yes":
#         return 1
#     else:
#         return 0

# def checklist(tasks):
#     completed = []
#     missed = []
#     for task in tasks:
#         result = asking(task)
#         if result == 1:
#             completed.append(task)
#         else:
#             missed.append(task)

#     total_tasks = len(tasks)
#     completed_tasks = len(completed)
#     percentage_completed = (completed_tasks / total_tasks) * 100

#     print (f"You have completed {completed_tasks}/{total_tasks} i.e. {percentage_completed:.2f}% of tasks today.")
#     if missed:
#         print("You missed the following tasks:")
#         for task in missed:
#             print(f"- {task}")
#     else:
#         print("Congratulations! You completed all your tasks today.")


# tasks = ["gym", "code", "journal", "create", "meal"]
# checklist(tasks)

# i want to write a code which has tkinter gui and has a checklist of tasks and when user clicks on the task it will be marked as done and when user clicks on the task again it will be marked as not done and at the end of the day it will show how many tasks were completed and how many were missed.
import tkinter as tk
tasks = ["gym", "code", "journal", "create", "meal"]

root = tk.Tk()
root.title("Daily Task Checklist")
task_vars = {}
for task in tasks:
    var = tk.BooleanVar()
    chk = tk.Checkbutton(root, text=task, variable=var)
    chk.pack(anchor='w', padx=20, pady=5)
    task_vars[task] = var

result_label = tk.Label(root, text="")
result_label.pack(pady=10)

def update_summary():
    completed = [task for task, var in task_vars.items() if var.get()]
    percent = (len(completed) / len(tasks) * 100) if tasks else 0.0
    result_label.config(text=f"Completed {len(completed)}/{len(tasks)} ({percent:.2f}%)")


tk.Button(root, text="Check Progress", command=update_summary).pack(pady=(0, 12))
root.mainloop()

