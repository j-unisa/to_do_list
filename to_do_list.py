from flask import Flask, render_template, redirect, request, jsonify
import sqlite3

app = Flask(__name__)

def init_db():
    """Initializes the database table if it does not exist."""
    connection = sqlite3.connect("to_do_list.db")
    db = connection.cursor()
    
    # Schema definition: Create a simple table with an auto-incrementing ID    
    db.execute("""
        CREATE TABLE IF NOT EXISTS to_do_list (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            task TEXT NOT NULL
        )
    """)
    connection.commit()
    connection.close()

# Run initialization on startup to ensure DB exists
init_db()

@app.route('/')
def index():
    """Homepage: Fetches and displays all active tasks."""    
    connection = sqlite3.connect("to_do_list.db")
    db = connection.cursor()

    # Retrieve all tasks to render in the template    
    all_tasks = db.execute("SELECT id, task FROM to_do_list")
    all_tasks = all_tasks.fetchall()

    # Always close the connection to prevent resource leaks
    connection.close()

    return render_template("index.html", all_tasks=all_tasks)


@app.route('/add_task', methods=["POST"])
def add_task():
    """Handles form submission to create a new task."""
    connection = sqlite3.connect("to_do_list.db")
    db = connection.cursor()

    task = request.form.get("task")

    # Server-side Validation: Ensure the user didn't submit an empty form
    if task:
        db.execute("INSERT INTO to_do_list (task) VALUES (?)", (task,))
        connection.commit()

    connection.close()
    return redirect('/')


@app.route('/delete_task/<task_id>', methods=['DELETE'])
def delete_task(task_id):
    """API Endpoint: Deletes a specific task via AJAX request."""
    connection = sqlite3.connect("to_do_list.db")
    db = connection.cursor()

    # Using placeholders (?) to prevent SQL Injection
    db.execute("DELETE FROM to_do_list WHERE id=?", (task_id,))
    connection.commit()
    connection.close()

    # Return JSON response so the frontend knows the deletion succeeded
    return jsonify({'message': 'Task deleted'}), 200


if __name__ == '__main__':
    app.run(debug=True)
