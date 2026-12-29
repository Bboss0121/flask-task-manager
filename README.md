# Flask Task Manager
Simple task manager built with Flask + SQLAlchemy.
Run: `cd task-manager && pip install -r requirements.txt && python app.py`
Then open http://127.0.0.1:5000/
Set FLASK_DEBUG=1 only for local development.

## Outputs (verified local run, 2026-12-29)
```text
POST /api/tasks {"title": "Learn Flask"} -> 201
POST /api/tasks {"title": "Build portfolio"} -> 201 {'completed': False, 'id': 2, 'title': 'Build portfolio'}
GET /api/tasks -> 200 [{'completed': False, 'id': 1, 'title': 'Learn Flask'}, {'completed': False, 'id': 2, 'title': 'Build portfolio'}]
PUT /api/tasks/1 {"completed": true} -> {'completed': True, 'id': 1, 'title': 'Learn Flask'}
GET / -> 200
```
