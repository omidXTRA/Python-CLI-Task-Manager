from tasks import Task, DeadlineTask, RecurringTask, PriorityTask
from collections import defaultdict
from utilities import log_activity, ensure_data_exists, confirmation_required
from Strategies import FilterStrategy
from Exceptions import *
import json 

class TaskManager:
    def __init__(self):
        """ Saving tasks into a dict for fast lookup
            and calling load() so that the file can be loaded when the object is created"""
        self.tasks = {}
        self.history = {}
        self.task_types = set(type(t).__name__ for t in self.tasks.values())
        self.load()

    def __contains__(self, title: str) -> bool:
        """Checking if a task title exists in the manager"""
        return title in self.tasks
    

    def get_titles(self):
        """ Returning a list of titles using a map and lambda function """
        return list(map(lambda t: t.title, self.tasks.values()))

    def get_completed(self):
        """ Retirning a list of completed tasks using filter and lambda function """
        return list(filter(lambda t: t.completed, self.tasks.values()))

    def get_task_dashboard(self) -> defaultdict:
        """Grouping tasks by their type"""
        grouped_tasks = defaultdict(list)
        for task in self.tasks.values():
            grouped_tasks[type(task).__name__].append(task)
        return grouped_tasks

    @log_activity("CREATE")
    def add_task(self,task: Task) -> None:
        """Adding tasks with a unique title"""
        if task.title in self.tasks:
            raise DuplicateTaskError('Title Already Exists! Choose another title!')
        task.attach(self)
        self.tasks[task.title] = task
        self.task_types.add(type(task).__name__)

    def search_task(self, keyword: str) -> list:
        """Searching tasks by keyword in title"""
        return [t for t in self.tasks.values() if keyword.lower() in t.title.lower()]

    @log_activity("Observer Action")
    def update(self, task: Task) -> None:
        print(f"[ACTION]: {task.title} was just marked complete")
    
    @log_activity('DELETE')
    @confirmation_required
    @ensure_data_exists
    def delete_task(self,task: Task) -> None:
        """Deleting tasks"""
        print(f'{task.title} Deleted')
        del self.tasks[task.title]

    @log_activity("UPDATE TITLE")
    @confirmation_required
    @ensure_data_exists
    def update_task_title(self,task: Task,new_title: str) -> None:
        """Updating tasks titles"""
        if new_title in self.tasks:
                raise DuplicateTaskError(f"Title already exists!")
        old_title = task.title
        task_obj = self.tasks.pop(old_title)
        task_obj.title = new_title
        self.tasks[new_title] = task_obj

    @ensure_data_exists
    def mark_complete(self,task: Task) -> None:
        """ Marking added tasks as complete"""
        if task in self.tasks.values():
            if task.completed:
                print('This is already set as complete')
            else:
                task.mark_complete()

    @ensure_data_exists
    def list_tasks(self,strategy: FilterStrategy) -> None:
        filtered_objects = strategy.filter(self.tasks)
        for i, t in enumerate(filtered_objects):
            print(f"{i} | {t}")
        

    def save_history(self) -> None:
        """Saving the activity log to LogEntry.json"""
        with open('LogEntry.json', 'w') as file:
            json.dump(self.history, file, indent=4)

    def load_history(self) -> None:
        try:
            with open('LogEntry.json', 'r') as log:
                logged = json.load(log)
                self.history.update(logged)
                print('EntryLog Loaded')
        except FileNotFoundError:
            print('No history found! starting from fresh')

    def save(self) -> None:
        """ First Transforming every object into its own dict
        then passing it into the file"""
        data = {title: task.to_dict() for title, task in self.tasks.items()}    
        with open('data.json', 'w') as file:
            json.dump(data, file,indent=4)
 
    def load(self) -> None:
        """ Creating and adding tasks based on the loaded data"""
        try:
            with open('data.json' , 'r') as file:
                data = json.load(file)
            for title, info in data.items():
                task_type = info.pop('model')
                self.add_task(TaskFactory.create_task(title, task_type, **info))
            print('data loaded!')
        except FileNotFoundError:
            print('No File found Starting from new')
    
    def __enter__(self):
        self.load_history()
        return self

    def __exit__(self, exc_type, exc, tb):
        self.save()
        self.save_history()
        return False

class TaskFactory:

    """ This class works like a factory,
    it gets information from the user, asks for the 
    requirements, creates tasks based on them and hands them
    to the manager class.
    The factory pattern is used here."""
    
    map = {'priority' : PriorityTask,
           'recurring': RecurringTask,
           'deadline': DeadlineTask,
           'basic': Task} # Maps string keys to their corresponding Task classes
    
    @staticmethod
    def get_requirements(task_type: str) -> list:
        """ Getting the requirements of the task that the user wants to create"""
        if task_type in TaskFactory.map.keys():
            task = TaskFactory.map[task_type]
            return task.required_fields 
        else:
            raise InvalidTaskError

    @staticmethod
    def create_task(title: str,task_type:str ,notes: str ="",**data) -> Task:
        """ Creating a task based on user input """
        target_class = TaskFactory.map[task_type]        
        task = target_class(title,notes=notes,**data)
        return task
    
    