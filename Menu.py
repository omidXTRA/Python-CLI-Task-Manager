from taskmanager import TaskFactory,TaskManager
from Strategies import *
from Exceptions import *
import re

def select_task_from_list(manager: TaskManager) -> Task:
    task_list = list(manager.tasks.values())
    for index, task in enumerate(task_list):
        print(f"{index} | {task}")
    user_choice = int(input('Choose by index: '))
    return task_list[user_choice]

def main():
    """ This is the Menu that the user is gonna interact with."""
    with TaskManager() as manager:

        print('Welcome to Cajun\'s Intelligent Task Management App')
        print('Loading Data....')

        while True:
            print("\n--- Main Menu ---")
            print("1. Create a Task")
            print("2. List Tasks")
            print("3. Mark Task Complete")
            print("4. Delete Task")
            print("5. Quick add")
            print("6. Update tasks")
            print("7. EntryLog")
            print("8. View DashBoard")
            print("9. Search Task")
            print("0. Exit")

            choice = input('Enter your choice: ').strip()

            match choice:
                case '1':
                    while True:
                        title = input('Title: ')
                        notes = input('Add a note(press Enter for skip): ')
                        task_type = input('Basic, Priority, Deadline, Recurring: ').lower().strip()
                        try:
                            requirements = TaskFactory.get_requirements(task_type)
                        except InvalidTaskError:
                            print('Invalid task type! Choose: basic, priority, deadline, recurring')
                            continue
                        data = {}
                        for requry in requirements:
                            answer = input(f'Enter {requry}: ')
                            data[requry] = answer
                        try:
                            task = TaskFactory.create_task(title,task_type,notes=notes,**data)
                            manager.add_task(task)
                            print(f"{task.title} Added!")
                            print('Task Created')
                            break
                        except (InvalidTaskError, DuplicateTaskError) as e:
                            print(e)
                case '2':
                    while True:
                        print('Filter options')
                        map_dict = {'0': AllTasksStrat(),
                                    '1': BasicTasksStrat(),
                                    '2': PriorityTaskStrat(),
                                    '3': DeadlineTaskStrat(),
                                    '4': RecurringTaskStrat(),
                                    '5': CompletedTaskStrat(),
                                    '6': IncompletedTaskStrat(),
                                    '7': DueSoonStrat()}
                        
                        for index, filter in map_dict.items():
                            print(f"{index} | {filter}")
                        filter = input('Choose: ')
                        if filter in map_dict:
                            selected_filter = map_dict[filter]
                            manager.list_tasks(selected_filter)
                            break
                        else:
                            print('Wrong input')
                            continue
                case '3':
                    task_to_comp = select_task_from_list(manager)
                    manager.mark_complete(task_to_comp)
                case '4':
                    task_to_del = select_task_from_list(manager) 
                    manager.delete_task(task_to_del)
                case '5':
                    print("Use key:value format to add info\nlike title:\"HW\" due:2026-00-00 priority:high")
                    user_input = input('Enter Info: ')
                    matches = re.findall(r'(\w+):("[^"]+"|\S+)', user_input)
                    
                    if not matches:
                        print('Error: Could not parse the string pls use the format mentioned!')
                        continue

                    parsed_info = {}
                    for key, value in matches:
                        parsed_info[key.lower()] = value.strip('"')

                    title = parsed_info.pop('title', 'Untitled Task')

                    if 'due' in parsed_info:
                        task_type = 'deadline'
                        parsed_info['deadline'] = parsed_info.pop('due')
                    elif 'priority' in parsed_info:
                        task_type = 'priority'
                    elif 'interval' in parsed_info:
                        task_type = 'recurring'
                    else:
                        task_type = 'basic'
                    try:
                        task = TaskFactory.create_task(title, task_type, **parsed_info)
                        manager.add_task(task)
                        print(f"{task.title} Added!")
                    except (DuplicateTaskError,InvalidTaskError) as e:
                        print(e)
                case '6':
                    try:
                        user_task = select_task_from_list(manager)
                    except (ValueError, IndexError):
                        print('Invalid input')
                        continue
                    user_map = {
                        "2": 'priority',
                        "3": 'deadline',
                        "4": 'interval',
                        "5": 'notes'
                    }
                    print("What do you want to update")
                    print("1. Title")
                    if hasattr(user_task, 'priority'):
                        print("2. Priority")
                    if hasattr(user_task, 'deadline'):
                        print("3. Deadline")
                    if hasattr(user_task, 'interval'):
                        print("4. Interval")
                    print("5. notes")
                    user_input = input('Choose: ')
                    if user_input == '1':
                        while True:
                            new_title = input('New title: ')
                            try:
                                manager.update_task_title(user_task, new_title)
                                print('Title Updated')
                                break
                            except (DuplicateTaskError, InvalidTaskError) as e:
                                print(e)
                    elif user_input in user_map:
                        new_attr = input(f'Choose new {user_map[user_input]}: ')
                        try:
                            setattr(user_task, user_map[user_input], new_attr)
                        except InvalidTaskError:
                            print('Some error happened try again')
                            continue
                    elif user_input == '5':
                        new_note = input('New note: ')
                        user_task.notes = new_note
                case '7':
                    for log in manager.history.values():
                        print(log)
                case '8':
                    dashboard = manager.get_task_dashboard()
                    for task_type, tasks in dashboard.items():
                        print(f'-- {task_type} ({len(tasks)}) --')
                        for t in tasks:
                            print(f"{t.title}")
                    
                    titles = manager.get_titles()
                    print(f"\nAll titles: {titles}")

                    completed = manager.get_completed()
                    print(f"\nCompleted ({len(completed)}): {[t.title for t in completed]}")
                case '9':
                    keyword = input('Search by title: ')
                    results = manager.search_task(keyword)
                    if results:
                        for t in results:
                            print(t)
                    else:
                        print('No tasks found!')
                case '0':
                    print('Saving data')
                    print('data saved')
                    print('Bye!')
                    break
                case _:
                    print('Invalid input')
                    continue


if __name__ == '__main__':
    main()
