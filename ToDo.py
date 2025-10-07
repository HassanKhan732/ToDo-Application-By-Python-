import tkinter as tk
from tkinter import messagebox
import json
import os

# File to save tasks
TASK_FILE = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, 'r') as file:
            return json.load(file)
    return []

# Save tasks to file
def save_tasks():
    with open(TASK_FILE, 'w') as file:
        json.dump(tasks, file)

# Add a new task
def add_task():
    task_text = entry.get().strip()
    if task_text:
        tasks.append({"text": task_text, "completed": False})
        entry.delete(0, tk.END)
        update_task_list()
        save_tasks()
    else:
        messagebox.showwarning("Warning", "Task cannot be empty!")

# Mark task as completed
def toggle_task(index):
    tasks[index]["completed"] = not tasks[index]["completed"]
    update_task_list()
    save_tasks()

# Delete task
def delete_task(index):
    tasks.pop(index)
    update_task_list()
    save_tasks()

# Update the task display
def update_task_list():
    for widget in scrollable_frame.winfo_children():
        widget.destroy()
    
    for i, task in enumerate(tasks):
        # Create a frame for each task with subtle border
        task_row = tk.Frame(
            scrollable_frame, 
            bg="#2E2E2E" if i % 2 == 0 else "#353535", 
            highlightbackground="#2196F3", 
            highlightthickness=1
        )
        task_row.pack(fill="x", pady=3, padx=5)
        
        # Checkbox for task completion
        chk_state = tk.BooleanVar(value=task["completed"])
        chk = tk.Checkbutton(
            task_row, 
            var=chk_state, 
            command=lambda idx=i: toggle_task(idx), 
            bg="#2E2E2E" if i % 2 == 0 else "#353535", 
            fg="white", 
            selectcolor="#2196F3", 
            activebackground="#2196F3"
        )
        chk.pack(side="left", padx=5)
        
        # Task text with strikethrough if completed
        font_style = ("Segoe UI", 10, "overstrike" if task["completed"] else "normal")
        lbl = tk.Label(
            task_row, 
            text=task["text"], 
            font=font_style, 
            fg="white" if not task["completed"] else "#BBBBBB", 
            bg="#2E2E2E" if i % 2 == 0 else "#353535"
        )
        lbl.pack(side="left", padx=5)
        
        # Delete button with icon-like text
        btn_delete = tk.Button(
            task_row, 
            text="✖", 
            command=lambda idx=i: delete_task(idx), 
            bg="#F44336", 
            fg="white", 
            font=("Segoe UI", 8), 
            width=3, 
            relief="flat", 
            activebackground="#D32F2F"
        )
        btn_delete.pack(side="right", padx=5)

# Initialize the main window
root = tk.Tk()
root.title("To-Do Sidebar")
root.configure(bg="#212121")

# Make window always on top and non-resizable
root.attributes("-topmost", True)
root.resizable(False, False)

# Set rectangular landscape window size and position (bottom-right)
window_width = 400
window_height = 200
screen_width = root.winfo_screenwidth()
screen_height = root.winfo_screenheight()
x_pos = screen_width - window_width - 10  # 10px from right edge
y_pos = screen_height - window_height - 40  # 40px from bottom (accounts for taskbar)
root.geometry(f"{window_width}x{window_height}+{x_pos}+{y_pos}")

# Add a border around the window
root.config(highlightbackground="#2196F3", highlightthickness=2)

# Title bar
title_label = tk.Label(
    root, 
    text="To-Do List", 
    font=("Segoe UI", 12, "bold"), 
    bg="#212121", 
    fg="white"
)
title_label.pack(pady=5)

# Task list
tasks = load_tasks()

# Input field and add button
entry_frame = tk.Frame(root, bg="#212121")
entry_frame.pack(fill="x", padx=8, pady=5)
entry = tk.Entry(
    entry_frame, 
    bg="#424242", 
    fg="white", 
    insertbackground="white", 
    font=("Segoe UI", 10), 
    relief="flat"
)
entry.pack(side="left", fill="x", expand=True, padx=(0, 5))
btn_add = tk.Button(
    entry_frame, 
    text="➕", 
    command=add_task, 
    bg="#2196F3", 
    fg="white", 
    font=("Segoe UI", 10), 
    relief="flat", 
    activebackground="#1976D2"
)
btn_add.pack(side="right")

# Create a canvas and scrollbar for tasks
task_frame = tk.Frame(root, bg="#212121")
task_frame.pack(fill="both", padx=5, pady=5)
canvas = tk.Canvas(task_frame, bg="#212121", highlightthickness=0)
scrollbar = tk.Scrollbar(task_frame, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas, bg="#212121")

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Initial task list update
update_task_list()

# Start the main loop
root.mainloop()