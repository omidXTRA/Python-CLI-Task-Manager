from tasks import *
from utilities import IncompleteTaskIter
from abc import ABC, abstractmethod
from typing import Iterable
from collections import defaultdict
from datetime import datetime, timedelta

""" The classes under this this is for the strategy pattern """

class FilterStrategy(ABC):
    """ Base Abstract class """
    @abstractmethod
    def filter(self,tasks: dict) -> Iterable: 
        pass

class AllTasksStrat(FilterStrategy):
    """ Returing All """
    def filter(self,tasks: dict) -> Iterable:
        return tasks.values()
    
    def __str__(self):return 'all'
    
class BasicTasksStrat(FilterStrategy):
    """ Returning Basic Tasks """
    def filter(self,tasks: dict) -> Iterable:
        return (t for t in tasks.values() if type(t) is Task)
    
    def __str__(self):return 'basic'
    
class PriorityTaskStrat(FilterStrategy):
    """ Returning Priority Tasks """
    def filter(self,tasks: dict) -> Iterable:
        return (t for t in tasks.values() if isinstance(t, PriorityTask))
    
    def __str__(self):return 'priority'
    
class DeadlineTaskStrat(FilterStrategy):
    """ Returning Deadline Tasks """
    def filter(self,tasks: dict) -> Iterable:
        return (t for t in tasks.values() if isinstance(t, DeadlineTask))
    
    def __str__(self):return 'deadline'
    
class RecurringTaskStrat(FilterStrategy):
    """ Returning Recurring Tasks """
    def filter(self,tasks: dict) -> Iterable:
        return (t for t in tasks.values() if isinstance(t, RecurringTask))

    def __str__(self):return 'recurring'
    
class IncompletedTaskStrat(FilterStrategy):
    """ Returning Incompleted Tasks """
    def filter(self,tasks: dict) -> Iterable:
        return IncompleteTaskIter(tasks)
    
    def __str__(self):return 'incompleted_tasks'
    
class CompletedTaskStrat(FilterStrategy):
    """ Returning Completed Tasks """
    def filter(self,tasks: dict) -> Iterable:
        for task in tasks.values():
            if task.completed:
                yield task  
    
    def __str__(self):return 'completed_tasks'

class DueSoonStrat(FilterStrategy):
    """ Returning Due Soon Tasks """
    def __init__(self, days=3):
        self.days = days

    def filter(self, tasks: dict) -> Iterable:
        threshold = datetime.now() + timedelta(days=self.days)
        return (t for t in tasks.values() 
                if isinstance(t, DeadlineTask) 
                and datetime.strptime(t.deadline, "%Y-%m-%d") <= threshold)
    
    def __str__(self): return 'due_soon'