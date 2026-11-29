# Task Tracking CLI

This command line interface tool will track and manage my tasks throughout my MSCS align program. It will track what I need to do, what I am doing, and what I have done.

## Demo
![Add task](demo_screenshots/add_task.png)
![List task](demo_screenshots/list_task.png)
![Add task](demo_screenshots/update_task.png)
![Add task](demo_screenshots/delete_task.png)

## Installation
1. Clone repository:
```bash
   git clone git@github.com:Eric-Ochir/Task-Tracker-CLI.git/Your-project-name
```
2. Create and activate a virtual environment:
```bash
   python3 -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```
3. Install the required dependencies:
```bash
   pip install -r requirements.txt
```
## Usage

Run the application with the following command:
python3 src/main.py --table "your table name" your command(add, list, update, delete)