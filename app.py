import os
from flask import Flask, jsonify, request, render_template
from flask_sqlalchemy import SQLAlchemy

def _db_uri():
    uri = os.environ.get("DATABASE_URL", "sqlite:///todo.db")
    # Render PostgreSQL uses 'postgres://' scheme; SQLAlchemy expects 'postgresql+psycopg2://'
    if uri.startswith("postgres://"):
        uri = uri.replace("postgres://", "postgresql+psycopg2://", 1)
    return uri

app = Flask(__name__, static_folder='static', template_folder='templates')
app.config["SQLALCHEMY_DATABASE_URI"] = _db_uri()
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

class Todo(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255), nullable=False)
    done = db.Column(db.Boolean, default=False, nullable=False)

    def to_dict(self):
        return {"id": self.id, "title": self.title, "done": self.done}

@app.before_request
def init_db():
  if not hasattr(app, "_db_initialized"):
    db.create_all()
    app._db_initialized = True
@app.get("/healthz")
def health():
    return "ok", 200

@app.get("/")
def index():
    return render_template("index.html")

@app.get("/api/todos")
def get_todos():
    todos = Todo.query.order_by(Todo.id.desc()).all()
    return jsonify([t.to_dict() for t in todos])

@app.post("/api/todos")
def create_todo():
    data = request.get_json(silent=True) or {}
    title = (data.get("title") or "").strip()
    if not title:
        return jsonify({"error": "Title is required"}), 400
    item = Todo(title=title, done=False)
    db.session.add(item)
    db.session.commit()
    return jsonify(item.to_dict()), 201

@app.patch("/api/todos/<int:todo_id>")
def toggle_todo(todo_id):
    item = Todo.query.get_or_404(todo_id)
    item.done = not item.done
    db.session.commit()
    return jsonify(item.to_dict())

@app.delete("/api/todos/<int:todo_id>")
def delete_todo(todo_id):
    item = Todo.query.get_or_404(todo_id)
    db.session.delete(item)
    db.session.commit()
    return "", 204

if __name__ == "__main__":
    # Local dev server
    app.run(host="127.0.0.1", port=5000, debug=True)
