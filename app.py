"""Graphical interface for the To-Do List application."""

import tkinter as tk
from tkinter import messagebox
from task_manager import add_task, delete_task, complete_task

tasks = []

def add_task_to_gui():
    """Validate a task and update the graphical interface."""
    description = task_entry.get()
    task = add_task(tasks, description)

    if task is None:
        messagebox.showwarning(
            "Invalid Task",
            "Please enter a task description."
        )
        return

    task_list.insert(tk.END, task["description"])
    task_entry.delete(0, tk.END)

def delete_task_from_gui():
    """Delete the selected task from the graphical interface."""
    selected = task_list.curselection()

    if selected:
        index = selected[0]
        delete_task(tasks, index)
        task_list.delete(index)

def complete_task_from_gui():
    """Mark the selected task as completed in the interface."""
    selected = task_list.curselection()

    if selected:
        index = selected[0]
        complete_task(tasks, index)
        task_list.itemconfig(index, fg="green")

# app window
window = tk.Tk()
window.title("My To-Do List")
window.geometry("400x480")


heading = tk.Label(window, text="My To-Do List", font=("Arial", 20))
heading.pack(pady=15)

instructions = tk.Label(
    window,
    text="Add a task or select one to complete or delete."
)
instructions.pack(pady=5)

# Text input field
task_entry = tk.Entry(window, width=35)
task_entry.pack(pady=10)
task_entry.focus_set()
task_entry.bind("<Return>", lambda event: add_task_to_gui())


# Add Task button
add_button = tk.Button(window, text="Add Task",
                       command=add_task_to_gui)
add_button.pack(pady=10)

task_list = tk.Listbox(window, width=40, height=10)
task_list.pack(pady=10)

delete_button = tk.Button(
    window,
    text="Delete Task",
    command=delete_task_from_gui
)
delete_button.pack(pady=5)

complete_button = tk.Button(
    window,
    text="Complete Task",
    command=complete_task_from_gui
)
complete_button.pack(pady=5)

# Keeps the application running
window.mainloop()
