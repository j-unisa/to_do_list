# Simple To-Do List Manager

## Overview
This is a straightforward application designed to help you organize your day. It provides a clean, easy-to-use interface where you can write down tasks you need to accomplish and remove them once they are complete.

Instead of requiring a manual save button, the application uses a lightweight database file (`to_do_list.db`) to store your information. This file updates automatically every time you add or remove a task, ensuring your list is always preserved even if you close the program or restart your computer.

## Features
* **Task Display:** View all your current to-do items in a single, organized list.
* **Quick Add:** Type a new task into the box and click "Add Task" to instantly save it.
* **Easy Delete:** Click the red "x" button next to any item to remove it from the list permanently.
* **Mobile Friendly:** The design is simple and works well on different screen sizes.

## How to Run the Application

To run this tool on your computer, you will need to have **Python** installed. You will also need a helper package called **Flask**.

### Step 1: Get the Code
If you are viewing this page online, you first need to download the files:
1. Click the green **Code** button near the top of this page.
2. Select **Download ZIP**.
3. Open the downloaded ZIP file and extract (unzip) the folder to a location on your computer, such as your Desktop.

### Step 2: Install the Helper Package
Open your computer's command terminal (Command Prompt on Windows or Terminal on Mac) and type the following command to install the necessary tool:

```bash
pip install flask
```

### Step 3: Organize the Files
Ensure the files are organized in folders exactly like this:

* **to_do_list.py** (This is the main program file)
* **templates/** (Create a folder named "templates")
    * `index.html`
    * `layout.html`
* **static/** (Create a folder named "static")
    * **css/** (Create a sub-folder named "css")
        * `style.css`
    * **js/** (Create a sub-folder named "js")
        * `script.js`

### Step 4: Start the Program
In your terminal, navigate to the folder where you saved the files and type:

```bash
python to_do_list.py
```

### Step 5: Open in Browser
Once the program is running, the terminal will show a web address (usually something like `http://127.0.0.1:5000/`). Open your web browser (like Chrome or Safari) and type that address into the navigation bar. You should see your To-Do List ready to use.

## File Descriptions
Here is a brief explanation of what each file in the project does:

* **to_do_list.py:** This is the "brain" of the application. It handles saving your tasks to the database and loading them when you open the page.
* **to_do_list.db:** This file will appear automatically in the same folder as to_do_list.py after you run the program. It is the storage file where your tasks are kept safe.
* **templates/ (index.html & layout.html):** These files control the structure of the webpage—where the text boxes and buttons appear on the screen.
* **static/style.css:** This file controls the look of the application, such as the background color, fonts, and button colors.
* **static/script.js:** This file handles the "click" actions, specifically communicating with the main program to remove a task without needing to refresh the entire page.

### Support
If you encounter any issues while running the application, please check that you have Python installed correctly and that your folders are named exactly as listed above.