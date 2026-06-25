import pytest
from unittest.mock import patch
from Exceptions import InvalidTaskError, DuplicateTaskError, TaskNotFoundError
from taskmanager import TaskManager,TaskFactory
from tasks import Task, DeadlineTask, PriorityTask, RecurringTask
from Strategies import AllTasksStrat

@pytest.fixture
def manager():
    manager = TaskManager()
    manager.tasks = {}
    manager.history = {}
    return manager

@pytest.fixture
def basic_task():
    return TaskFactory.create_task('Test Basic', 'basic', notes='just a test')

@pytest.fixture
def priority_task():
    return TaskFactory.create_task("Test Priority", 'priority', notes="", priority='high')

@pytest.fixture
def recurring_task():
    return TaskFactory.create_task('Test Recurring', 'recurring', interval='daily')

def test_add_task(manager: TaskManager, basic_task: Task):
    manager.add_task(basic_task)

    assert 'Test Basic' in manager.tasks
    assert len(manager.tasks) == 1

def test_add_duplicate_task_raises_error(manager: TaskManager, basic_task: Task):
    manager.add_task(basic_task)

    with pytest.raises(DuplicateTaskError):
        manager.add_task(basic_task)

    
@patch('builtins.input', return_value='y')
def test_delete_task(mock_input, manager: TaskManager, basic_task: Task):
    manager.add_task(basic_task)
    manager.delete_task(basic_task)

    assert "Test Basic" not in manager.tasks
    assert len(manager.tasks) == 0

@patch('builtins.input', return_value='y')
def test_update_task_title(mock_input, manager: TaskManager, basic_task: Task):
    manager.add_task(basic_task)
    manager.update_task_title(basic_task, 'New Title')

    assert "Test Basic" not in manager.tasks
    assert 'New Title' in manager.tasks
    assert manager.tasks["New Title"].title == "New Title"


def test_mark_complete(manager, basic_task: Task):
    manager.add_task(basic_task)

    assert basic_task.completed is False
    manager.mark_complete(basic_task)
    assert basic_task.completed is True

def test_invalid_deadline_format(manager):
    with pytest.raises(InvalidTaskError):
        TaskFactory.create_task('Bad', 'deadline', deadline='not-a-date')

def test_invalid_priority(manager):
    with pytest.raises(InvalidTaskError):
        TaskFactory.create_task('Bad', 'priority', priority='ultra')

def test_recurring_task_stays_incomplete(manager, recurring_task: Task):
    manager.add_task(recurring_task)
    manager.mark_complete(recurring_task)
    assert recurring_task.completed is False

def test_empty_manager_raises_error(manager):
    with pytest.raises(TaskNotFoundError):
        manager.list_tasks(AllTasksStrat())

@patch('builtins.input', return_value='y')
def test_update_title_to_duplicate_raises_error(mock_input, manager, basic_task):
    task2 = TaskFactory.create_task('Other Task', 'basic')
    manager.add_task(basic_task)
    manager.add_task(task2)
    with pytest.raises(DuplicateTaskError):
        manager.update_task_title(basic_task, 'Other Task')

def test_search_task(manager, basic_task):
    manager.add_task(basic_task)
    results = manager.search_task('Test')
    assert len(results) == 1
    assert results[0].title == 'Test Basic'

def test_task_types_set_updates(manager, basic_task, priority_task):
    manager.add_task(basic_task)
    manager.add_task(priority_task)
    assert 'Task' in manager.task_types
    assert 'PriorityTask' in manager.task_types