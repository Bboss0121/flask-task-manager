import os
# Flask: The web framework that receives incoming HTTP requests and sends responses.
# render_template: Loads HTML files from the 'templates/' directory.
# request: Contains data sent by the browser (e.g., JSON payloads from fetch requests).
# jsonify: Converts Python dictionaries/lists into JSON strings for API responses.
from flask import Flask, render_template, request, jsonify

# SQLAlchemy: An Object Relational Mapper (ORM).
# It allows us to interact with our SQLite database using Python classes and objects
# instead of writing raw SQL commands.
from flask_sqlalchemy import SQLAlchemy

# Initialize the Flask application
app = Flask(__name__)

# Configure the SQLite database connection.
# 'sqlite:///tasks.db' tells Flask to save a file named 'tasks.db' inside the project folder.
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasks.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize SQLAlchemy with our Flask app
db = SQLAlchemy(app)

# ==========================================
# DATABASE MODEL
# ==========================================
# A "Model" defines the structure of a database table.
# Each attribute (id, title, completed) maps to a column in SQLite.
class Task(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    completed = db.Column(db.Boolean, default=False)

    # Helper function to convert a Task object into a Python dictionary.
    # This makes it easy to convert to JSON when responding to the frontend.
    def to_dict(self):
        return {
            "id": self.id,
            "title": self.title,
            "completed": self.completed
        }

# Create database tables automatically inside an application context
with app.app_context():
    db.create_all()

# ==========================================
# ROUTES & API ENDPOINTS
# ==========================================

# 1. Main Page Route
# Serves the index.html page when users navigate to http://127.0.0.1:5000/
@app.route('/')
def home():
    return render_template('index.html')

# 2. Get All Tasks API (GET request)
@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    # Query all records from the 'task' table in the database
    tasks = Task.query.all()
    # Convert each Task object into a dictionary and return as JSON list
    return jsonify([task.to_dict() for task in tasks])

# 3. Add a New Task API (POST request)
@app.route('/api/tasks', methods=['POST'])
def add_task():
    # Get JSON payload sent from JavaScript fetch() call
    data = request.get_json()

    if not data or 'title' not in data or not data['title'].strip():
        return jsonify({"error": "Task title is required"}), 400

    # Create a new Task instance
    new_task = Task(title=data['title'].strip())

    # Save to database
    db.session.add(new_task)
    db.session.commit()

    return jsonify(new_task.to_dict()), 201

# 4. Toggle/Update Task Completion Status (PUT request)
@app.route('/api/tasks/<int:task_id>', methods=['PUT'])
def update_task(task_id):
    # Find task by ID or return 404 error if not found
    task = Task.query.get_or_404(task_id)

    data = request.get_json()
    if 'completed' in data:
        task.completed = data['completed']
    if 'title' in data and data['title'].strip():
        task.title = data['title'].strip()

    db.session.commit()
    return jsonify(task.to_dict())

# 5. Delete a Task API (DELETE request)
@app.route('/api/tasks/<int:task_id>', methods=['DELETE'])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": "Task deleted successfully"})

if __name__ == '__main__':
    app.run(debug=os.environ.get("FLASK_DEBUG") == "1")
