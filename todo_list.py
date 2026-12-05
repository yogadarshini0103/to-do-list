# TO DO LIST - Python + MySQL
import mysql.connector as ms

# connect to the database once
db = ms.connect(host='localhost', user='root', passwd='your_password_here', database='to_do_list')
mc = db.cursor()


# helper to print one task row
def show(row):
    no, name, date, deadline, status = row
    print(no, ':', name, ':', date, ':', deadline, ':', status)


# helper to print many rows
def show_all(rows, empty_msg):
    if len(rows) == 0:
        print(empty_msg)
    else:
        for row in rows:
            show(row)


# 1. add a task
def add_task():
    no = int(input('Enter task number: '))
    name = input('Enter task name: ')
    date = input('Enter date : ')
    deadline = input('Enter deadline: ')
    status = input('Enter status: ')

    mc.execute('insert into task values (%s, %s, %s, %s, %s)',
               (no, name, date, deadline, status))
    db.commit()
    print('\nTask details inserted successfully!\n')

    print('---------------------ALL TASKS---------------------\n')
    mc.execute('select * from task')
    show_all(mc.fetchall(), 'No tasks found.')


# 2. update status
def update_status():
    name = input('Enter task name to update status : ')
    status = input('Enter new status ( Pending / In progress / Completed ) : ')

    mc.execute('update task set status = %s where task_name = %s', (status, name))
    db.commit()

    if mc.rowcount == 0:
        print('\nTask name not found, Try again')
    else:
        print('\nStatus updated successfully!!!')
        print('\n------------------------UPDATED TO DO LIST-------------------------\n')
        mc.execute('select * from task')
        show_all(mc.fetchall(), 'No tasks found.')


# 3. view tasks
def all_tasks():
    mc.execute('select * from task order by deadline')
    print()
    show_all(mc.fetchall(), 'No tasks found.')


def completed_tasks():
    mc.execute("select * from task where status = 'completed'")
    show_all(mc.fetchall(), 'No tasks are completed.')


def pending_tasks():
    mc.execute("select * from task where status = 'pending'")
    show_all(mc.fetchall(), 'No pending tasks.')


def inprogress_tasks():
    mc.execute("select * from task where status = 'in progress'")
    show_all(mc.fetchall(), 'No tasks are in progress.')


def search_task():
    name = input('Enter task name to be searched: ')
    mc.execute('select * from task where task_name = %s', (name,))
    print()
    show_all(mc.fetchall(), 'Task name not found, Enter correct task name.')


# 4. delete a task
def delete_task():
    name = input('Enter task name to be removed : ')
    mc.execute('delete from task where task_name = %s', (name,))
    db.commit()

    if mc.rowcount == 0:
        print('\nTask name not found, Try again')
    else:
        print('\nTask deleted successfully!')


# MAIN MENU
again = 'y'
while again.lower() == 'y':
    print('-----------------------------------TO DO LIST📝----------------------------------')
    print('')
    print('1.ADD A TASK')
    print('2.UPDATE TASK STATUS')
    print('3.VIEW TASK')
    print('4.DELETE TASK')
    choice = input('\nEnter your choice to modify/search your to do list: ')

    if choice == '1':
        add_task()

    elif choice == '2':
        update_status()

    elif choice == '3':
        print('\n----------------DISPLAYING TASKS----------------')
        print('')
        print('a. Display all tasks')
        print('b. Display completed tasks')
        print('c. Display pending tasks')
        print('d. Display tasks in progress')
        print('e. Search with name')
        print('')
        view = input('Enter your choice: ').lower()

        if view == 'a':
            all_tasks()
        elif view == 'b':
            completed_tasks()
        elif view == 'c':
            pending_tasks()
        elif view == 'd':
            inprogress_tasks()
        elif view == 'e':
            search_task()
        else:
            print('Invalid option \n TRY AGAIN')

    elif choice == '4':
        delete_task()

    else:
        print('INVALID ENTRY TRY AGAIN')

    again = input('\nDO YOU WANT TO CONTINUE? (y/n) : ')
    print()
    print('---------------------------------------👍---------------------------------------\n')

mc.close()
db.close()
