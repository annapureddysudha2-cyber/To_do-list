from flask import Flask, render_template_string, request, redirect

app = Flask(__name__)

tasks = []

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>To-Do List</title>
    <style>
        body {
            background-color: lightblue;
            text-align: center;
            font-family: Arial, sans-serif;
        }

        h1 {
            color: darkblue;
        }
    </style>
</head>
<body>

    <h1>To-Do List</h1>

    <form method="POST" action="/add">
        <input type="text" name="task" placeholder="Enter Task">
        <button type="submit">Add Task</button>
    </form>

    <ul>
        {% for task in tasks %}
        <li>{{ task }}</li>
        {% endfor %}
    </ul>

    <form method="POST" action="/clear">
        <button type="submit">Clear All Tasks</button>
    </form>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML, tasks=tasks)

@app.route("/add", methods=["POST"])
def add():
    task = request.form["task"]
    if task:
        tasks.append(task)
    return redirect("/")

@app.route("/clear", methods=["POST"])
def clear():
    tasks.clear()
    return redirect("/")

app.run(debug=True)