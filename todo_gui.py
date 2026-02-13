"""
GUI-based To-Do List Application using Tkinter
This module provides a graphical interface for managing tasks.
"""

import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from datetime import datetime
import json
import os
from typing import List, Dict


class TodoApp:
    """Main GUI application class for the To-Do List."""
    
    def __init__(self, root):
        """Initialize the GUI application."""
        self.root = root
        self.root.title("To-Do List Application")
        self.root.geometry("900x600")
        self.root.configure(bg="#f0f0f0")
        
        self.filename = "tasks.json"
        self.tasks = self.load_tasks()
        
        self.setup_ui()
        self.refresh_task_list()
    
    def load_tasks(self) -> List[Dict]:
        """Load tasks from JSON file."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, 'r') as f:
                    return json.load(f)
            except json.JSONDecodeError:
                return []
        return []
    
    def save_tasks(self):
        """Save tasks to JSON file."""
        with open(self.filename, 'w') as f:
            json.dump(self.tasks, f, indent=4)
    
    def setup_ui(self):
        """Set up the user interface."""
        # Title
        title_frame = tk.Frame(self.root, bg="#4a90e2", height=60)
        title_frame.pack(fill=tk.X)
        title_frame.pack_propagate(False)
        
        title_label = tk.Label(
            title_frame,
            text="📝 TO-DO LIST APPLICATION",
            font=("Arial", 20, "bold"),
            bg="#4a90e2",
            fg="white"
        )
        title_label.pack(pady=15)
        
        # Main container
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Left panel - Input section
        left_frame = tk.Frame(main_frame, bg="white", relief=tk.RAISED, borderwidth=2)
        left_frame.pack(side=tk.LEFT, fill=tk.BOTH, padx=(0, 5), pady=0, expand=False)
        
        input_label = tk.Label(
            left_frame,
            text="Add New Task",
            font=("Arial", 14, "bold"),
            bg="white"
        )
        input_label.pack(pady=10)
        
        # Task title
        tk.Label(left_frame, text="Title:", bg="white", font=("Arial", 10)).pack(anchor=tk.W, padx=10)
        self.title_entry = tk.Entry(left_frame, width=30, font=("Arial", 10))
        self.title_entry.pack(padx=10, pady=5)
        
        # Task description
        tk.Label(left_frame, text="Description:", bg="white", font=("Arial", 10)).pack(anchor=tk.W, padx=10)
        self.desc_text = tk.Text(left_frame, width=30, height=5, font=("Arial", 10))
        self.desc_text.pack(padx=10, pady=5)
        
        # Priority
        tk.Label(left_frame, text="Priority:", bg="white", font=("Arial", 10)).pack(anchor=tk.W, padx=10)
        self.priority_var = tk.StringVar(value="medium")
        priority_frame = tk.Frame(left_frame, bg="white")
        priority_frame.pack(pady=5)
        
        priorities = [("Low", "low"), ("Medium", "medium"), ("High", "high")]
        for text, value in priorities:
            tk.Radiobutton(
                priority_frame,
                text=text,
                variable=self.priority_var,
                value=value,
                bg="white",
                font=("Arial", 9)
            ).pack(side=tk.LEFT, padx=5)
        
        # Add button
        add_button = tk.Button(
            left_frame,
            text="➕ Add Task",
            command=self.add_task,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 11, "bold"),
            cursor="hand2",
            relief=tk.RAISED,
            borderwidth=2
        )
        add_button.pack(pady=15, padx=10, fill=tk.X)
        
        # Filter section
        filter_label = tk.Label(
            left_frame,
            text="Filter Tasks",
            font=("Arial", 14, "bold"),
            bg="white"
        )
        filter_label.pack(pady=(20, 10))
        
        self.filter_var = tk.StringVar(value="all")
        filters = [("All", "all"), ("Pending", "pending"), ("Completed", "completed")]
        
        for text, value in filters:
            tk.Radiobutton(
                left_frame,
                text=text,
                variable=self.filter_var,
                value=value,
                bg="white",
                font=("Arial", 10),
                command=self.refresh_task_list
            ).pack(anchor=tk.W, padx=20, pady=2)
        
        # Right panel - Task list
        right_frame = tk.Frame(main_frame, bg="white", relief=tk.RAISED, borderwidth=2)
        right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True, padx=(5, 0), pady=0)
        
        list_label = tk.Label(
            right_frame,
            text="Your Tasks",
            font=("Arial", 14, "bold"),
            bg="white"
        )
        list_label.pack(pady=10)
        
        # Treeview for tasks
        tree_frame = tk.Frame(right_frame, bg="white")
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=5)
        
        # Scrollbars
        vsb = ttk.Scrollbar(tree_frame, orient="vertical")
        hsb = ttk.Scrollbar(tree_frame, orient="horizontal")
        
        self.tree = ttk.Treeview(
            tree_frame,
            columns=("ID", "Title", "Priority", "Status", "Created"),
            show="headings",
            yscrollcommand=vsb.set,
            xscrollcommand=hsb.set
        )
        
        vsb.config(command=self.tree.yview)
        hsb.config(command=self.tree.xview)
        
        # Column headings
        self.tree.heading("ID", text="ID")
        self.tree.heading("Title", text="Title")
        self.tree.heading("Priority", text="Priority")
        self.tree.heading("Status", text="Status")
        self.tree.heading("Created", text="Created")
        
        # Column widths
        self.tree.column("ID", width=40, anchor=tk.CENTER)
        self.tree.column("Title", width=250)
        self.tree.column("Priority", width=80, anchor=tk.CENTER)
        self.tree.column("Status", width=100, anchor=tk.CENTER)
        self.tree.column("Created", width=150, anchor=tk.CENTER)
        
        self.tree.grid(row=0, column=0, sticky="nsew")
        vsb.grid(row=0, column=1, sticky="ns")
        hsb.grid(row=1, column=0, sticky="ew")
        
        tree_frame.grid_rowconfigure(0, weight=1)
        tree_frame.grid_columnconfigure(0, weight=1)
        
        # Bind double-click to view details
        self.tree.bind("<Double-1>", self.view_task_details)
        
        # Button frame
        button_frame = tk.Frame(right_frame, bg="white")
        button_frame.pack(pady=10)
        
        buttons = [
            ("📋 View Details", self.view_task_details_button, "#2196F3"),
            ("✏️ Edit", self.edit_task, "#FF9800"),
            ("✓ Complete", self.complete_task, "#4CAF50"),
            ("🗑️ Delete", self.delete_task, "#F44336"),
            ("🧹 Clear Completed", self.clear_completed, "#9C27B0")
        ]
        
        for text, command, color in buttons:
            btn = tk.Button(
                button_frame,
                text=text,
                command=command,
                bg=color,
                fg="white",
                font=("Arial", 9, "bold"),
                cursor="hand2",
                relief=tk.RAISED,
                borderwidth=2,
                width=15
            )
            btn.pack(side=tk.LEFT, padx=5)
    
    def add_task(self):
        """Add a new task."""
        title = self.title_entry.get().strip()
        if not title:
            messagebox.showwarning("Warning", "Task title cannot be empty!")
            return
        
        description = self.desc_text.get("1.0", tk.END).strip()
        priority = self.priority_var.get()
        
        task = {
            "id": len(self.tasks) + 1,
            "title": title,
            "description": description,
            "priority": priority,
            "completed": False,
            "created_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "completed_at": None
        }
        
        self.tasks.append(task)
        self.save_tasks()
        
        # Clear inputs
        self.title_entry.delete(0, tk.END)
        self.desc_text.delete("1.0", tk.END)
        self.priority_var.set("medium")
        
        self.refresh_task_list()
        messagebox.showinfo("Success", "Task added successfully!")
    
    def refresh_task_list(self):
        """Refresh the task list display."""
        # Clear existing items
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Filter tasks
        filter_value = self.filter_var.get()
        filtered_tasks = self.tasks
        
        if filter_value == "pending":
            filtered_tasks = [t for t in self.tasks if not t["completed"]]
        elif filter_value == "completed":
            filtered_tasks = [t for t in self.tasks if t["completed"]]
        
        # Add tasks to tree
        for task in filtered_tasks:
            status = "✓ Completed" if task["completed"] else "⊗ Pending"
            self.tree.insert(
                "",
                tk.END,
                values=(
                    task["id"],
                    task["title"],
                    task["priority"].capitalize(),
                    status,
                    task["created_at"]
                ),
                tags=("completed" if task["completed"] else "pending",)
            )
        
        # Style tags
        self.tree.tag_configure("completed", background="#d4edda")
        self.tree.tag_configure("pending", background="#fff3cd")
    
    def get_selected_task(self):
        """Get the currently selected task."""
        selection = self.tree.selection()
        if not selection:
            messagebox.showwarning("Warning", "Please select a task!")
            return None
        
        item = self.tree.item(selection[0])
        task_id = item["values"][0]
        
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None
    
    def view_task_details_button(self):
        """View details of selected task (button version)."""
        self.view_task_details(None)
    
    def view_task_details(self, event):
        """View detailed information about a task."""
        task = self.get_selected_task()
        if not task:
            return
        
        details = f"""
Task ID: {task['id']}
Title: {task['title']}
Description: {task['description'] or 'No description'}
Priority: {task['priority'].capitalize()}
Status: {'Completed' if task['completed'] else 'Pending'}
Created: {task['created_at']}
Completed: {task['completed_at'] or 'Not completed yet'}
        """
        
        messagebox.showinfo("Task Details", details)
    
    def edit_task(self):
        """Edit an existing task."""
        task = self.get_selected_task()
        if not task:
            return
        
        # Create edit dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Edit Task")
        dialog.geometry("400x350")
        dialog.configure(bg="white")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Title
        tk.Label(dialog, text="Title:", bg="white", font=("Arial", 10)).pack(anchor=tk.W, padx=20, pady=(20, 5))
        title_entry = tk.Entry(dialog, width=50, font=("Arial", 10))
        title_entry.insert(0, task["title"])
        title_entry.pack(padx=20)
        
        # Description
        tk.Label(dialog, text="Description:", bg="white", font=("Arial", 10)).pack(anchor=tk.W, padx=20, pady=(10, 5))
        desc_text = tk.Text(dialog, width=50, height=6, font=("Arial", 10))
        desc_text.insert("1.0", task["description"])
        desc_text.pack(padx=20)
        
        # Priority
        tk.Label(dialog, text="Priority:", bg="white", font=("Arial", 10)).pack(anchor=tk.W, padx=20, pady=(10, 5))
        priority_var = tk.StringVar(value=task["priority"])
        priority_frame = tk.Frame(dialog, bg="white")
        priority_frame.pack(pady=5)
        
        for text, value in [("Low", "low"), ("Medium", "medium"), ("High", "high")]:
            tk.Radiobutton(
                priority_frame,
                text=text,
                variable=priority_var,
                value=value,
                bg="white"
            ).pack(side=tk.LEFT, padx=10)
        
        def save_changes():
            new_title = title_entry.get().strip()
            if not new_title:
                messagebox.showwarning("Warning", "Title cannot be empty!")
                return
            
            task["title"] = new_title
            task["description"] = desc_text.get("1.0", tk.END).strip()
            task["priority"] = priority_var.get()
            
            self.save_tasks()
            self.refresh_task_list()
            dialog.destroy()
            messagebox.showinfo("Success", "Task updated successfully!")
        
        # Buttons
        btn_frame = tk.Frame(dialog, bg="white")
        btn_frame.pack(pady=20)
        
        tk.Button(
            btn_frame,
            text="Save",
            command=save_changes,
            bg="#4CAF50",
            fg="white",
            font=("Arial", 10, "bold"),
            width=10
        ).pack(side=tk.LEFT, padx=5)
        
        tk.Button(
            btn_frame,
            text="Cancel",
            command=dialog.destroy,
            bg="#757575",
            fg="white",
            font=("Arial", 10, "bold"),
            width=10
        ).pack(side=tk.LEFT, padx=5)
    
    def complete_task(self):
        """Mark a task as completed."""
        task = self.get_selected_task()
        if not task:
            return
        
        if task["completed"]:
            messagebox.showinfo("Info", "Task is already completed!")
            return
        
        task["completed"] = True
        task["completed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        self.save_tasks()
        self.refresh_task_list()
        messagebox.showinfo("Success", "Task marked as completed!")
    
    def delete_task(self):
        """Delete a task."""
        task = self.get_selected_task()
        if not task:
            return
        
        if messagebox.askyesno("Confirm", f"Are you sure you want to delete '{task['title']}'?"):
            self.tasks.remove(task)
            
            # Reindex tasks
            for i, t in enumerate(self.tasks, 1):
                t["id"] = i
            
            self.save_tasks()
            self.refresh_task_list()
            messagebox.showinfo("Success", "Task deleted successfully!")
    
    def clear_completed(self):
        """Remove all completed tasks."""
        completed_count = sum(1 for t in self.tasks if t["completed"])
        
        if completed_count == 0:
            messagebox.showinfo("Info", "No completed tasks to clear!")
            return
        
        if messagebox.askyesno("Confirm", f"Delete {completed_count} completed task(s)?"):
            self.tasks = [t for t in self.tasks if not t["completed"]]
            
            # Reindex tasks
            for i, t in enumerate(self.tasks, 1):
                t["id"] = i
            
            self.save_tasks()
            self.refresh_task_list()
            messagebox.showinfo("Success", f"Removed {completed_count} completed task(s)!")


def main():
    """Main function to run the GUI application."""
    root = tk.Tk()
    app = TodoApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
