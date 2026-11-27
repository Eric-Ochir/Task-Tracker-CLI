from cli import Task_Cli
import pytest


@pytest.fixture
def tester_obj():
    """
    This function creates an instance of Task_Cli class once and lets me use CLI object directly instead of declaring new instance for each test.
    """
    return Task_Cli()

def testing_add(tester_obj):
    """
    This function tests to see if "add" command is working properly and its arguments are getting passed to parser. 
    It also checks if "parse" method of an instance of Task_Cli class.
    """
    args = tester_obj.parse(["add", "Learn Java", "11-27-2026"])
    assert args.command == "add"
    assert args.name == "Learn Java"
    assert args.deadline == "11-27-2026"


def testing_reading(tester_obj):
    """
    This function tests proper operation of "list" command and its arguments. 
    Specifically, I tested both selecting single task and listing tasks between two poits. 
    I did not test listing all because it is default way to list tasks and does not require optional argument.
    It also checks if "parse" method of Task_Cli object.
    """
    #Test for reading single task
    args = tester_obj.parse(["list", "--id", "1"])
    assert args.command == "list"
    assert args.id == 1

    #test for reading tasks between two points
    args = tester_obj.parse(["list", "--starting", "2", "--ending", "10"])
    assert args.command == "list"
    assert args.starting == 2
    assert args.ending == 10


def testing_update(tester_obj):
    """
    This function tests to see if "update" command is working properly. 
    It also checks if "parse" method of Task_Cli object.
    """
    #Updating name and deadline 
    args = tester_obj.parse(["update", "13", "--name", "Learn Quant trading", "--deadline", "12-22-2026"])
    assert args.command == "update"
    assert args.id == 13
    assert args.name == "Learn Quant trading"
    assert args.deadline == "12-22-2026"

    #updating status

    args = tester_obj.parse(["update", "1", "--status", "in progress"])
    assert args.status == "in progress"

def testing_delete(tester_obj):
    """
    This function tests to see if "delete command is working properly. 
    It also checks if "parse" method of Task_Cli object.
    """
    args = tester_obj.parse(["delete", "3"])
    assert args.command == "delete"
    assert args.id == 3