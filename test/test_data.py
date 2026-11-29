import pytest
import sqlite3
from data_handler import Task_table

@pytest.fixture
def db_connection():
    conn = sqlite3.connect(":memory:")
    yield conn
    conn.close()

@pytest.fixture
def tester_model(db_connection):
    model = Task_table("test_table", db_connection)
    model.create_table()
    return model


def test_create_table(tester_model):
    exists = tester_model.connection.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='test_table'")
    assert exists.fetchone() is not None

def test_crud_task(tester_model):
    """
    This function tests Create, Read, Update, and Delete methods of database object. The get_task method plays role to get task from table which helps to test other methods while testing Read.

    """
    #Creating task
    tester_model.add_task("Complete task tracker project", "12-01-2026")
    result = tester_model.get_task(1)
    assert len(result) == 4
    first_task = tester_model.row_list()[0]
    assert first_task == "1. Complete task tracker project deadline: 12-01-2026 status: not started"

    #Updating task_name, and its status
    tester_model.update_task_name("Add chat bot to task tracker", 1)
    updated = tester_model.row_list()[0]
    assert updated == "1. Add chat bot to task tracker deadline: 12-01-2026 status: not started"

    #Updating task_deadline
    tester_model.update_task_deadline("11-26-2026", 1)
    updated_deadline = tester_model.get_task(1)[2]
    assert updated_deadline == "11-26-2026"

    #Updating task_status to in_progress
    tester_model.mark_in_progress(1)
    in_progress = tester_model.get_task(1)[3]
    assert in_progress == "in progress"

    #Updating task_status to completed
    tester_model.mark_completed(1)
    completed = tester_model.get_task(1)[3]
    assert completed == "completed"
    
    #Deleting task
    tester_model.delete_task(1)
    rows = tester_model.connection.execute(f"SELECT * FROM {tester_model.table_name}").fetchall()
    assert rows == []
def test_len_of_table(tester_model):
    tester_model.add_task("Complete homework", "11-30-3020")
    length = tester_model.table_size()
    assert length == 1