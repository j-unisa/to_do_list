from flask import Flask, render_template, redirect, request, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    connection = sqlite3.connect("to_do_list.db")
    db = connection.cursor()
    # Create table if it doesn't exist
    db.execute("""
        CREATE TABLE IF NOT EXISTS to_do_list (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()

# Initialize the DB when the script runs
init_db()

@app.route('/')
def index():
    # Creates access to database
    connection = sqlite3.connect("to_do_list.db")

    # Enables ability for SQL queries
    db = connection.cursor()

    all_tasks = db.execute("SELECT id, task FROM to_do_list")

    # List of tuples (each tuple contains id and task)
    all_tasks = all_tasks.fetchall()

    connection.close()

    return render_template("index.html", all_tasks=all_tasks)


@app.route('/add_task', methods=["POST"])
def add_task():
    connection = sqlite3.connect("to_do_list.db")
    db = connection.cursor()


    task = request.form.get("task")

    # VALIDATION: Only add to DB if the user actually typed something
    if task:
        db.execute("INSERT INTO to_do_list (task) VALUES (?)", (task,))
        connection.commit()

    connection.close()
    return redirect('/')


@app.route('/delete_task/<task_id>', methods=['DELETE'])
def delete_task(task_id):
    connection = sqlite3.connect("to_do_list.db")
    db = connection.cursor()

    # Remove task from database
    db.execute("DELETE FROM to_do_list WHERE id=?", (task_id,))
    connection.commit()
    connection.close()

    return jsonify({'message': 'Task deleted'}), 200


if __name__ == '__main__':
    app.run(debug=True)
    