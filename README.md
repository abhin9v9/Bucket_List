# To-Do List Application

A comprehensive To-Do List application built with Python, featuring both a command-line interface (CLI) and a graphical user interface (GUI).

## Features

✨ **Core Functionality**
- Create, read, update, and delete tasks
- Mark tasks as completed
- Set task priorities (low, medium, high)
- Add descriptions to tasks
- Filter tasks by status (all, pending, completed)
- Persistent storage using JSON

🖥️ **Two Interfaces**
- **CLI Version**: Simple command-line interface for quick task management
- **GUI Version**: User-friendly graphical interface built with Tkinter

## Installation

### Requirements
- Python 3.6 or higher
- Tkinter (usually comes with Python)

### Setup
1. Clone or download this repository
2. Navigate to the project directory
3. No additional packages required - uses only Python standard library!

## Usage

### Command-Line Interface (CLI)

Run the CLI version:
```bash
python todo_cli.py
```

**Menu Options:**
1. Add a new task
2. View all tasks
3. View pending tasks
4. View completed tasks
5. View task details
6. Update a task
7. Mark task as completed
8. Delete a task
9. Clear completed tasks
0. Exit

### Graphical User Interface (GUI)

Run the GUI version:
```bash
python todo_gui.py
```

**GUI Features:**
- **Left Panel**: Add new tasks with title, description, and priority
- **Right Panel**: View and manage tasks in a table format
- **Filter Options**: Switch between all, pending, and completed tasks
- **Action Buttons**: 
  - View Details: See full task information
  - Edit: Modify task details
  - Complete: Mark task as done
  - Delete: Remove a task
  - Clear Completed: Remove all completed tasks

## File Structure

```
todo/
│
├── todo_cli.py          # Command-line interface version
├── todo_gui.py          # GUI version (Tkinter)
├── tasks.json           # Data storage (auto-generated)
└── README.md            # This file
```

## Data Storage

Tasks are stored in `tasks.json` with the following structure:

```json
[
    {
        "id": 1,
        "title": "Task title",
        "description": "Task description",
        "priority": "medium",
        "completed": false,
        "created_at": "2025-10-03 12:00:00",
        "completed_at": null
    }
]
```

## Examples

### CLI Example
```
Enter your choice (0-9): 1
Enter task title: Complete Python project
Enter task description (optional): Finish the todo app
Enter priority (low/medium/high) [default: medium]: high
✓ Task added successfully! (ID: 1)
```

### GUI Example
1. Fill in the title: "Complete Python project"
2. Add description: "Finish the todo app"
3. Select priority: High
4. Click "➕ Add Task"
5. Task appears in the list with all details

## Features Breakdown

### Task Properties
- **ID**: Unique identifier (auto-generated)
- **Title**: Task name (required)
- **Description**: Additional details (optional)
- **Priority**: Low, Medium, or High
- **Status**: Pending or Completed
- **Created At**: Timestamp when task was created
- **Completed At**: Timestamp when task was completed

### Operations
- **Create**: Add new tasks with all properties
- **Read**: View tasks in list or detailed view
- **Update**: Edit task title, description, and priority
- **Delete**: Remove individual tasks or clear all completed tasks
- **Complete**: Mark tasks as done with timestamp

## Tips

1. **Regular Backups**: The `tasks.json` file contains all your data. Back it up regularly.
2. **Priority Management**: Use priorities to focus on important tasks first.
3. **Clear Completed**: Regularly clear completed tasks to keep your list manageable.
4. **Descriptions**: Add detailed descriptions for complex tasks.
5. **Double-Click**: In the GUI, double-click a task to quickly view its details.

## Troubleshooting

**Issue**: GUI doesn't start
- **Solution**: Ensure Tkinter is installed. On some Linux systems, install it with:
  ```bash
  sudo apt-get install python3-tk
  ```

**Issue**: Tasks not saving
- **Solution**: Check file permissions in the directory. Ensure Python can write to `tasks.json`.

**Issue**: JSON decode error
- **Solution**: Delete or backup `tasks.json` and restart the application.

## Future Enhancements

Possible improvements for this project:
- 🔔 Add due dates and reminders
- 🏷️ Add tags/categories for better organization
- 🔍 Search functionality
- 📊 Statistics and productivity insights
- 🌙 Dark mode for GUI
- ☁️ Cloud synchronization
- 📱 Mobile app version
- 👥 Multi-user support

## License

This project is open source and available for educational purposes.

## Contributing

Feel free to fork this project and submit pull requests with improvements!

## Author

Created as a Python learning project for task management.

---

**Enjoy organizing your tasks! 📝✨**
