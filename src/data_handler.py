import sqlite3
class Task_table:
    def __init__(self, table_name, connection):
        self.connection = connection
        self.table_name = table_name
    def create_table(self):
        self.connection.execute(f"CREATE TABLE {self.table_name} (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, deadline TEXT), status TEXT DEFAULT 'not started' ")
    
    def add_task(self, task_name, task_deadline):
        self.connection.execute(f"INSERT INTO {self.table_name} (name, deadline) VALUES (?, ?)", (task_name, task_deadline))

    def get_task(self, id):
        self.connection.execute(f"SELECT id, name, deadline FROM {self.table_name} WHERE id = ?", (id, ))
        return self.connection.fetchone()
        
    def update_task_description(self, new_name, id):
        self.connection.execute(f"UPDATE {self.table_name} SET name = ? WHERE id = ?", (new_name, id))

    def update_task_description(self, new_deadline, id):
        self.connection.execute(f"UPDATE {self.table_name} SET deadline = ? WHERE id = ?", (new_deadline, id))

    def mark_in_progress(self, id):
         self.connection.execute(f"UPDATE {self.table_name} SET status = ? WHERE id = ?", ("in progress", id))
         
    def mark_completed(self, id):
        self.connection.execute(f"UPDATE {self.table_name} SET status = ? WHERE id = ?", ("completed", id))

    def delete_task(self, id):
        self.connection.execute(f"DELETE FROM {self.table_name} WHERE id = ?", (id,))

    def __str__(self):
        self.connection.execute(f"SELECT id, name, deadline, status FROM {self.name}")
        rows = self.connection.fechtall()
        for row in rows:
            return f"{row[0]}. {row[1]} deadline: {row[2]} status: {row[3]}"
