import sys
import psycopg
from psycopg import errors


with psycopg.connect("dbname=funnytodo user=liam") as conn:

    # Open a cursor to perform database operations
    with conn.cursor() as cur:

        # Execute a command: this creates a new table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS task (
                task_name text PRIMARY KEY,
                completed BOOLEAN DEFAULT FALSE,
                assigned_to TEXT DEFAULT 'No one'
                )
            """)
            
            
def main():
    while True:
        action_raw = input("what would you like to do? Type verbatum view/create/checkoff/delete/leave:")
        action = action_raw.lower().replace(" ", "")

        if action == "":
            print("You said nothing....")

        elif action == "view":
            tasks = get_all()
            for task in tasks:
                print(f"{task[0]}, {task[1]}")

        elif action == "create":
            task_name = input("what is the name of your quest!")
            add_element(task_name)

        elif action == "checkoff":
            task_name = input("What is the name of the quest you have completed?")
            checkedOff(task_name)

        elif action == "delete":
            task_name = input("What is the quest you have decided to vanish?")
            delete_element(task_name)

        elif action == "leave":
            sys.exit()
        else:
            print("That is not a valid action traveler!")


def get_all():
    

    with psycopg.connect("dbname=funnytodo user=liam") as conn:

        # Open a cursor to perform database operations
        with conn.cursor() as cur:
            cur.execute(
                "SELECT * FROM task"
            )

            all_rows = cur.fetchall()

        return all_rows

def add_element(task_name):

    try:

        with psycopg.connect("dbname=funnytodo user=liam") as conn:

            # Open a cursor to perform database operations
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO task (task_name) VALUES (%s)",
                    (task_name,)
                )
    except errors.UniqueViolation:
        return
    print("This ran with no errors!")



def delete_element(task_name):

    with psycopg.connect("dbname=funnytodo user=liam") as conn:

        # Open a cursor to perform database operations
        with conn.cursor() as cur:
            cur.execute(
                       " DELETE FROM task WHERE task_name = %s;",
                        
                        (task_name,)
                        )

            if cur.rowcount == 0:
                print("Quest does not exist!")
                return


def checkedOff(task_name):
        with psycopg.connect("dbname=funnytodo user=liam") as conn:

            # Open a cursor to perform database operations
            with conn.cursor() as cur:
                cur.execute(
                        " UPDATE task SET completed = NOT completed WHERE task_name = %s;",
                            
                            (task_name,)
                            )
            if cur.rowcount == 0:
                print("Quest does not exist!")
                return
main()
