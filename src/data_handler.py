import sqlite3
class Task_table:
    """
    This class defines every behavior of my custom database obj which is basically a table but it can create, read, update and delete its rows. 
    Parameters: It takes two parameters
    1. Name of the table: Which helps to manage multiple tables with same behavior later.
    2. Connection to sqlite file which helps to perform sqlite operations in itself.
    """
    def __init__(self, table_name, connection):
        self.connection = connection
        self.table_name = table_name
    def create_table(self):
        """
        This method is to create a table based on name and connection that were provided. The table has id, name, deadline, and status columns.
        """
        self.connection.execute(f"CREATE TABLE IF NOT EXISTS {self.table_name} (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, deadline TEXT, status TEXT DEFAULT 'not started')")
    
    def add_task(self, task_name, task_deadline):
        """
        This method adds task to the table and takes 2 string parameters from outisde. When new task gets created id and status will be assigned automatically.
        1. Name of the task
        2. Deadline of the task. 
        """
        self.connection.execute(f"INSERT INTO {self.table_name} (name, deadline) VALUES (?, ?)", (task_name, task_deadline))
        self.connection.commit()

    def get_task(self, id):
        """
        This method is for selecting specific task from the table by using the unique id. It only takes id as a parameter.
        """
        return self.connection.execute(f"SELECT id, name, deadline, status FROM {self.table_name} WHERE id = ?", (id, )).fetchone()
        
    def update_task_name(self, new_name, id):
        """
        This method is for updating name of current task by using its id to select the correct task. It takes new value for the name column and id of the task.
        """
        self.connection.execute(f"UPDATE {self.table_name} SET name = ? WHERE id = ?", (new_name, id))
        self.connection.commit()

    def update_task_deadline(self, new_deadline, id):
        """
        This method is for updating deadline of current task by using its id to select the correct task. It takes new value for the deadline column and id of the task.
        """
        self.connection.execute(f"UPDATE {self.table_name} SET deadline = ? WHERE id = ?", (new_deadline, id))
        self.connection.commit()

    def mark_in_progress(self, id):
         """
         This method is to set value of status column of specific task to "in_progress" from "not started". It takes id of task to select the correct task.
         """
         self.connection.execute(f"UPDATE {self.table_name} SET status = ? WHERE id = ?", ("in progress", id))
         self.connection.commit()
         
    def mark_completed(self, id):
        """
        This method is to set value of status column of specific task to "completed". It takes id of task to select the correct task.
        """
        self.connection.execute(f"UPDATE {self.table_name} SET status = ? WHERE id = ?", ("completed", id))
        self.connection.commit()

    def delete_task(self, id):
        """
        This method is for deleting specific task by selecting based on id of the task. It only takes id as a parameter
        """
        self.connection.execute(f"DELETE FROM {self.table_name} WHERE id = ?", (id,))
        self.connection.commit()

    def row_dict(self):
        """
        This method is for printing tasks in the table. It iterates through each row of table and prints them.
        """
        rows = self.connection.execute(f"SELECT id, name, deadline, status FROM {self.table_name}").fetchall()
        self.connection.commit()
        return {row[0] : f"{row[0]}. {row[1]} deadline: {row[2]} status: {row[3]}" for row in rows}

    def table_size(self):
        """
        This function is for finding how many tasks inside the table.
        """
        ids = self.connection.execute(f"SELECT id FROM {self.table_name}").fetchall()
        self.connection.commit()
        clean_ids = [id[0] for id in ids]
        return clean_ids[-1]

