from datetime import datetime
from Exceptions import *
from tasks import Task

def log_activity(action_name: str) -> callable:
    """Decorator that logs every action to history"""
    def decorator(func: callable) -> callable:
        def wrapper(self, *args, **kwargs) -> any:
            result = func(self, *args, **kwargs)
            if args:
                task_title = args[0].title if hasattr(args[0], 'title') else args[0]
            else:
                task_title = 'System action'
            
            current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            log_entry = f"[Time: {current_time}] ACTION: {action_name} | TITLE: {task_title}"
            self.history[current_time] = log_entry
            return result
        return wrapper
    return decorator
   
def ensure_data_exists(func: callable) -> callable:
    """Decorator that checks tasks exist before running"""
    def wrapper(self, *args, **kwargs) -> any:
        if not self.tasks:
            raise(TaskNotFoundError('No Tasks found in memory! first add a task'))
        return func(self, *args, **kwargs)
    return wrapper

def confirmation_required(func: callable) -> callable:
    """Decorator that asks user confirmation before running"""
    def wrapper(self, *args, **kwargs) -> any:
        user_input = input('Are you sure you want to do this action(y/n)? ')
        if user_input.lower() == 'y':
            return func(self, *args, **kwargs)
        print("Action Cancelled.")
        return None
    return wrapper
        
class IncompleteTaskIter:
    """ An iterator that iterates through incompleted tasks """
    def __init__(self, task_dict):
        self._tasks = list(task_dict.values())
        self._index = 0

    def __iter__(self) -> 'IncompleteTaskIter':
        """Returns the iterator object itself"""
        return self
    
    def __next__(self) -> 'Task':
        """Returns next incomplete task, raises StopIteration when exhausted"""
        while self._index < len(self._tasks):
            current_task = self._tasks[self._index]
            self._index += 1
            if not current_task.completed:
                return current_task
        raise StopIteration 
    

