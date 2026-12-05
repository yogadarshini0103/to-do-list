# to-do-list
# To Do List

A menu-driven command-line program built with Python and MySQL to manage daily tasks.

Features
- Add a task (number, name, date, deadline, status)
- Update task status (Pending / In progress / Completed)
- View all tasks, sorted by deadline
- View completed, pending, or in-progress tasks
- Search a task by name
- Delete a task

 Requirements
- Python 3
- MySQL Server
- mysql-connector-python (`pip install mysql-connector-python`)

Database Setup
Run this in MySQL:

    CREATE DATABASE to_do_list;
    USE to_do_list;
    CREATE TABLE task (
        task_no INT PRIMARY KEY,
        task_name VARCHAR(100),
        task_date VARCHAR(20),
        deadline VARCHAR(20),
        status VARCHAR(20)
    );

How to Run
1. Open the `.py` file and replace `your_password_here` with your MySQL password.
2. Run: `python todo_list_simple.py`

License
This project is licensed under the MIT License.
