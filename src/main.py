from data_handler import Task_table
from cli import Task_Cli
import sqlite3
def main():
    conn = sqlite3.connect('tasks.sqlite')
    cli_ui = Task_Cli()
    args = cli_ui.parse()
    if args.table is not None:
        db = Task_table(args.table, conn)
    else:
        db = Task_table("tasks", conn)
    db.create_table()
    
    try:
        #Checking if user performs add task command and validates its arguments
        if args.command == "add":
            if not args.name.strip():
                raise("Task name cannot be empty!")

            if not args.deadline.strip():
                raise("Task deadline cannot be empty")

            db.add_task(args.name, args.deadline)
            print(f"Task: '{args.name}' is on the {args.table} now")

        #Checking if user performs list task command and validate its arguments
        elif args.command == "list":
            #Figure out why it is returning None instead of task   
            if args.id is not None:
                if args.id < 1 and args.id > db.table_size():
                    raise("ID is out of range")
                print(f"Printhing task with id: {args.id}")
                print(db.row_dict().get(args.id))

            #figure out why this is not printing any task
            else:
                for value in db.row_dict().values():
                    print("Printing all tasks")
                    print(value)

        #Checking if user performs update task command and validates its arguments
        elif args.command == "update":
            if args.id is not None:
                if not args.id <= db.table_size() or not args.id > 0:
                    raise("Task ID is out range")
            if args.name is not None:
                db.update_task_name(args.name, args.id)
                print(f"Name of task with id: {args.id} has changed to {args.name}")

            if args.deadline is not None:
                db.update_task_deadline(args.deadline, args.id)
                print(f"Deadline of task with id: {args.id} has changed to {args.deadline}")

            if args.status == "in progress":
                db.mark_in_progress(args.id)
                print(f"Status of task with id: {args.id} has changed to in progress")

            if args.status == "completed":
                db.mark_completed(args.id)
                print(f"Status of task with id: {args.id} has changed to completed")
        
        #Checking if user performs delete task command and validates its argument
        elif args.command == "delete":
            if args.id is not None:
                if not args.id <= db.table_size() or not args.id > 0:
                    raise("Task ID is out range")
                db.delete_task(args.id)
                print(f"Task with ID {args.id} is deleted")
        
    except ValueError as e:
        print(f"Input Error: {e}")
    except SystemError:
        pass
    finally:
        conn.close()


if __name__ == "__main__":
    main()