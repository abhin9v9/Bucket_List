"""
Command-Line To-Do List Application
This module provides a CLI interface for managing tasks.
"""

import json
import os
from datetime import datetime
from typing import List, Dict


class TodoList:
    """Main class for managing todo tasks."""
    
    def __init__(self, filename: str = "tasks.json"):
        """Initialize the TodoList with a JSON file for storage."""
        self.filename = filename
        self.tasks = self.load_tasks()
    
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
    
    def add_task(self, title: str, description: str = "", priority: str = "medium"):
        """Add a new task to the list."""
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
        print(f"✓ Task added successfully! (ID: {task['id']})")
    
    def view_tasks(self, filter_completed: bool = None):
        """Display all tasks or filter by completion status."""
        if not self.tasks:
            print("\nNo tasks found!")
            return
        
        filtered_tasks = self.tasks
        if filter_completed is not None:
            filtered_tasks = [t for t in self.tasks if t["completed"] == filter_completed]
        
        if not filtered_tasks:
            status = "completed" if filter_completed else "pending"
            print(f"\nNo {status} tasks found!")
            return
        
        print("\n" + "="*80)
        print(f"{'ID':<5} {'Title':<30} {'Priority':<10} {'Status':<10} {'Created':<20}")
        print("="*80)
        
        for task in filtered_tasks:
            status = "✓ Done" if task["completed"] else "⊗ Pending"
            print(f"{task['id']:<5} {task['title'][:28]:<30} {task['priority']:<10} {status:<10} {task['created_at']:<20}")
        
        print("="*80 + "\n")
    
    def view_task_details(self, task_id: int):
        """View detailed information about a specific task."""
        task = self.get_task_by_id(task_id)
        if task:
            print("\n" + "="*80)
            print(f"Task ID: {task['id']}")
            print(f"Title: {task['title']}")
            print(f"Description: {task['description'] or 'No description'}")
            print(f"Priority: {task['priority']}")
            print(f"Status: {'Completed' if task['completed'] else 'Pending'}")
            print(f"Created: {task['created_at']}")
            if task['completed_at']:
                print(f"Completed: {task['completed_at']}")
            print("="*80 + "\n")
        else:
            print(f"\n✗ Task with ID {task_id} not found!")
    
    def get_task_by_id(self, task_id: int) -> Dict:
        """Get a task by its ID."""
        for task in self.tasks:
            if task["id"] == task_id:
                return task
        return None
    
    def update_task(self, task_id: int, title: str = None, description: str = None, priority: str = None):
        """Update an existing task."""
        task = self.get_task_by_id(task_id)
        if task:
            if title:
                task["title"] = title
            if description is not None:
                task["description"] = description
            if priority:
                task["priority"] = priority
            self.save_tasks()
            print(f"✓ Task {task_id} updated successfully!")
        else:
            print(f"\n✗ Task with ID {task_id} not found!")
    
    def complete_task(self, task_id: int):
        """Mark a task as completed."""
        task = self.get_task_by_id(task_id)
        if task:
            task["completed"] = True
            task["completed_at"] = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            self.save_tasks()
            print(f"✓ Task {task_id} marked as completed!")
        else:
            print(f"\n✗ Task with ID {task_id} not found!")
    
    def delete_task(self, task_id: int):
        """Delete a task from the list."""
        task = self.get_task_by_id(task_id)
        if task:
            self.tasks.remove(task)
            # Reindex tasks
            for i, t in enumerate(self.tasks, 1):
                t["id"] = i
            self.save_tasks()
            print(f"✓ Task deleted successfully!")
        else:
            print(f"\n✗ Task with ID {task_id} not found!")
    
    def clear_completed(self):
        """Remove all completed tasks."""
        initial_count = len(self.tasks)
        self.tasks = [t for t in self.tasks if not t["completed"]]
        # Reindex tasks
        for i, t in enumerate(self.tasks, 1):
            t["id"] = i
        self.save_tasks()
        removed = initial_count - len(self.tasks)
        print(f"✓ Removed {removed} completed task(s)!")


def print_menu():
    """Display the main menu."""
    print("\n" + "="*80)
    print(" "*30 + "TO-DO LIST APPLICATION")
    print("="*80)
    print("1. Add a new task")
    print("2. View all tasks")
    print("3. View pending tasks")
    print("4. View completed tasks")
    print("5. View task details")
    print("6. Update a task")
    print("7. Mark task as completed")
    print("8. Delete a task")
    print("9. Clear completed tasks")
    print("0. Exit")
    print("="*80)


def main():
    """Main function to run the CLI application."""
    todo = TodoList()
    
    while True:
        print_menu()
        choice = input("\nEnter your choice (0-9): ").strip()
        
        if choice == "1":
            title = input("Enter task title: ").strip()
            if not title:
                print("✗ Title cannot be empty!")
                continue
            description = input("Enter task description (optional): ").strip()
            priority = input("Enter priority (low/medium/high) [default: medium]: ").strip().lower()
            if priority not in ["low", "medium", "high"]:
                priority = "medium"
            todo.add_task(title, description, priority)
        
        elif choice == "2":
            todo.view_tasks()
        
        elif choice == "3":
            todo.view_tasks(filter_completed=False)
        
        elif choice == "4":
            todo.view_tasks(filter_completed=True)
        
        elif choice == "5":
            try:
                task_id = int(input("Enter task ID: ").strip())
                todo.view_task_details(task_id)
            except ValueError:
                print("✗ Invalid ID! Please enter a number.")
        
        elif choice == "6":
            try:
                task_id = int(input("Enter task ID to update: ").strip())
                print("Leave blank to keep current value")
                title = input("New title: ").strip()
                description = input("New description: ").strip()
                priority = input("New priority (low/medium/high): ").strip().lower()
                
                if priority and priority not in ["low", "medium", "high"]:
                    print("✗ Invalid priority! Using current value.")
                    priority = None
                
                todo.update_task(
                    task_id,
                    title if title else None,
                    description if description else None,
                    priority
                )
            except ValueError:
                print("✗ Invalid ID! Please enter a number.")
        
        elif choice == "7":
            try:
                task_id = int(input("Enter task ID to mark as completed: ").strip())
                todo.complete_task(task_id)
            except ValueError:
                print("✗ Invalid ID! Please enter a number.")
        
        elif choice == "8":
            try:
                task_id = int(input("Enter task ID to delete: ").strip())
                confirm = input(f"Are you sure you want to delete task {task_id}? (y/n): ").strip().lower()
                if confirm == 'y':
                    todo.delete_task(task_id)
                else:
                    print("Deletion cancelled.")
            except ValueError:
                print("✗ Invalid ID! Please enter a number.")
        
        elif choice == "9":
            confirm = input("Are you sure you want to delete all completed tasks? (y/n): ").strip().lower()
            if confirm == 'y':
                todo.clear_completed()
            else:
                print("Operation cancelled.")
        
        elif choice == "0":
            print("\nThank you for using To-Do List Application!")
            break
        
        else:
            print("\n✗ Invalid choice! Please select a valid option (0-9).")


if __name__ == "__main__":
    main()
