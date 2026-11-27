import argparse

class Task_Cli:
    """
    This defines every behavior of CLI object. An instance of this class will serve as a connection of User interface and Database.

    Attributes
    parser: Main parser obj which holds every parsed agruments and sub parsers.
    subparser: Sub parser obj which is a specific holder for each command's argument.
    _add_command: Private method for pasring arguments of add command which takes new task's name and deadline from user.
    _list_command: Private method for parsing arguments of list command which lets user to see sliced list of tasks, all tasks, or specific one task.
    _update_command: Private method for parsing arguments of update command. User can use update command to update task name, task deadline and task status. 
    _delete_method: Private method for parsing arguments of delete command. User can enter ID of task that will be deleted.
    parse method: Method to parse the arguments when user enters them.
    """
    def __init__(self):
        self.parser = argparse.ArgumentParser()
        self.subparser = self.parser.add_subparsers(dest="command", required=True)
        self._add_command()
        self._list_command()
        self._update_command()
        self._delete_command()


    def _add_command(self):
        """
        This method defines parser for parsing arguments of add command and sets its argument positional arguments. 
        """
        add_parser = self.subparser.add_parser("add", help="Add a new task")
        add_parser.add_argument("name", type=str, help="Task to be added")
        add_parser.add_argument("deadline", type=str, help="Deadline of the task")

    def _list_command(self):
        """
        This method defines parser for parsing arguments of list command and sets its optional arguments. If user won't pass any argument it will set list all as default.
        """
        list_parser = self.subparser.add_parser("list", help="List tasks (all tasks by default)")
        list_parser.add_argument("--starting", type=int, help="Starting point of list of task")
        list_parser.add_argument("--ending", type=int, help="Starting point of list of task")
        list_parser.add_argument("--id", type=int, help="ID of printing task")


    def _update_command(self):
        """
        This method defines parser for update command along with its positional argument "id" and positional arguments name, deadline, status which are things user can update.
        """
        update_parser = self.subparser.add_parser("update", help="Update name of task")
        update_parser.add_argument("id", type=int, help="ID of updating task")
        update_parser.add_argument("--name", type=str, help="New task name")
        update_parser.add_argument("--deadline", type=str, help="New task deadline(e.g., 01-11-2002)")
        update_parser.add_argument("--status", choices=["in progress", "completed"], help="New task status")

    def _delete_command(self):
        """
        This method defines parser for delete command along with its only positional argument "id". 
        """
        delete_parser = self.subparser.add_parser("delete", help="Delete task")
        delete_parser.add_argument("id", type=int, help="ID of deleting task")

    def parse(self, raw_args=None):
        """
        This method is for running the parsing process to put user input into parser. 
        Passing raw_args parameter is for testing the CLI obj. I will pass list of fake strings when I test it. Assigning it to None is way to handle when applicaion deal with actual user inputs. 
        """
        #Commit this change to git
        return self.parser.parse_args(raw_args)
