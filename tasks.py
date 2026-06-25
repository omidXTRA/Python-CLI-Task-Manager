from Exceptions import *
import re

class Task:
    """Base task class"""
    required_fields = []
    def __init__(self, title: str,notes: str = "",completed: bool = False, **kwargs):
        self.title = title
        self.completed = completed
        self.notes = notes
        self._observers = []

    def attach(self, observer) -> None:
        """Attaching an observer to this task"""
        if observer not in self._observers:
            self._observers.append(observer)
    
    def notify(self) -> None:
        """Notifying all observers of a state change"""
        for observer in self._observers:
            observer.update(self)

    def mark_complete(self) -> None:
        self.completed=True   
        self.notify()

    def to_dict(self) -> dict:
        ''' Transforming class Data into JSON 
            file format for serilization'''
        return {'model': 'basic',
                'notes': self.notes,
                'completed': self.completed}
    
    def __str__(self):
        note_string = f"Notes: {self.notes}" if self.notes else ""
        return f"{self.title:<8}| {note_string} | Completed = {self.completed}  "
    
    def __repr__(self):
        return f"Task('{self.title}',notes={self.notes}, completed={self.completed})"

class DeadlineTask(Task):
    """Task with a deadline date"""
    required_fields = ['deadline']  # A required data for creating this task
    def __init__(self,title ,deadline: str , completed=False, **kwargs):
        super().__init__(title, completed=completed, **kwargs)
        self.deadline = deadline

    def to_dict(self) -> dict:
        """Same as the one in the parent class"""
        data = super().to_dict()
        data.update({
            'model': 'deadline',
            'deadline': self.deadline
        })
        return data
      
    @property
    def deadline(self) -> str:
        return self._deadline
    
    @deadline.setter
    def deadline(self, date: str) -> None:
        """Parsing user input for valid datetime format"""
        if not re.match(r"^\d{4}-\d{2}-\d{2}$", date):
            raise InvalidTaskError(f'{date} is invalid | Date must be in YYYY-MM-DD format')
        
        self._deadline = date

    def __str__(self):
        base_str = super().__str__()
        return f"{base_str} | Deadline: {self.deadline}"
    
    def __repr__(self):
        return f"DeadlineTask('{self.title}', {self.deadline}, completed={self.completed})"

class PriorityTask(Task):
    """Task with a priority level"""
    required_fields = ['priority'] # required data for creating the object
    def __init__(self, title ,priority: str, completed=False, **kwargs):
        super().__init__(title, completed=completed, **kwargs)
        self.priority = priority

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            'model': 'priority',
            'priority': self.priority
        })
        return data
    
    @property
    def priority(self) -> str:
        return self._priority
    
    @priority.setter
    def priority(self, value: str) -> None:
        if not re.match(r'^(low|medium|high)$', value, re.IGNORECASE):
            raise InvalidTaskError(f"'{value}' is invalid | Priority should be between: \"high|medium|low\" ")
        self._priority = value.lower()

    def __str__(self):
        base_str = super().__str__()
        return f"{base_str} | Priority: {self.priority}"

    def __repr__(self):
        return f"PriorityTask('{self.title}', {self.priority}, completed={self.completed})"

class RecurringTask(Task):
    """Task that repeats at a set interval"""
    required_fields = ['interval']  # required data
    def __init__(self, title,interval, completed=False, **kwargs):
        super().__init__(title, completed=completed, **kwargs)
        self.interval = interval

    def to_dict(self) -> dict:
        data = super().to_dict()
        data.update({
            'model': 'recurring',
            'interval': self.interval
        })
        return data
    
    @property
    def interval(self) -> str:
        return self._interval

    @interval.setter
    def interval(self,value: str) -> None:

        if not re.match(r"^(daily|weekly|monthly)$", value, re.IGNORECASE):
            raise InvalidTaskError(f"'{value}' is invalid | Interval should be one of these : \"daily|weekly|monthly|\" ")
        
        self._interval = value.lower()

    def __str__(self):
        base_str = super().__str__()
        return f"{base_str} | Interval: {self.interval}"
    
    def mark_complete(self) -> None:
        """ Becuase recurring tasks cannot technically be completed
            had to over write the parent method"""
        print(f"Task {self.title} Completed. Recurring for next {self.interval}")
        self.completed = False
        self.notify()

    def __repr__(self):
        return f"RecurringTask('{self.title}', {self.interval}, completed={self.completed})"

