from flask import Flask, request, render_template_string

app = Flask(__name__)
notes = []

# A simple HTML template injected directly into the Python file
HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head>
    <title>Docker Notes App</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 500px; margin: 50px auto; }
        input[type="text"] { width: 70%; padding: 8px; }
        button { padding: 8px 15px; cursor: pointer; }
        li { margin-bottom: 10px; }
    </style>
</head>
<body>
    <h2>🐳 My Docker Notes</h2>
    <form method="POST" action="/add">
        <input type="text" name="note" placeholder="Type a note here..." required>
        <button type="submit">Add Note</button>
    </form>
    <ul>
        {% for note in notes %}
            <li>{{ note }}</li>
        {% endfor %}
    </ul>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(HTML_TEMPLATE, notes=notes)

@app.route('/add', methods=['POST'])
def add_note():
    new_note = request.form.get('note')
    if new_note:
        notes.append(new_note)
    return render_template_string(HTML_TEMPLATE, notes=notes)

if __name__ == '__main__':
    # Binds to 0.0.0.0 so it is accessible from outside the Docker container
    app.run(host='0.0.0.0', port=5000)