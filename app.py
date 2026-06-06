from flask import Flask, request

app = Flask(__name__)

todos = {
    "1": {"title": "Buy milk", "done": False},
    "2": {"title": "Walk the dog", "done": False}
}

@app.route('/todos', methods=['GET'])
def get_todos():
    return str(todos)

@app.route('/add-todo', methods=['POST'])
def add_todo():
    title = request.form['title']
    todos[len(todos) + 1] = {"title": title, "done": False}
    return f'Todo "{title}" added successfully.'

if __name__ == '__main__':
    app.run(debug=True)
