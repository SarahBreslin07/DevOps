"""Graphical interface for the To-Do List application."""

import tkinter as tk
from task_manager import add_task

tasks = []

def add_task_to_gui():
    """Add a task and update the graphical interface."""
    description = task_entry.get()

    add_task(tasks, description)

    task_list.insert(tk.END, description)

    task_entry.delete(0, tk.END)

# app window
window = tk.Tk()
window.title("My To-Do List")
window.geometry("400x400")


heading = tk.Label(window, text="My To-Do List", font=("Arial", 20))
heading.pack(pady=15)

# Text input field
task_entry = tk.Entry(window, width=35)
task_entry.pack(pady=10)

# Add Task button
add_button = tk.Button(window, text="Add Task",
                       command=add_task_to_gui)
add_button.pack(pady=10)

task_list = tk.Listbox(window, width=40, height=10)
task_list.pack(pady=10)

# Keeps the application running
window.mainloop()
