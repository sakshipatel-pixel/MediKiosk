from flask import Flask, jsonify, request, render_template
from pathlib import Path
import sqlite3
import json
from datetime import datetime, timezone

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "medikiosk.sqlite3"
app = Flask(__name__)
app.config["JSON_AS_ASCII"] = False


def connect_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.execute("""CREATE TABLE IF NOT EXISTS patients (
        id TEXT PRIMARY KEY,
        created_at TEXT NOT NULL,
        payload TEXT NOT NULL
    )""")
    conn.commit()
    return conn


def init_db():
    conn = connect_db()
    conn.close()


@app.get("/")
def home():
    return render_template("index.html")


@app.get("/api/health")
def health():
    return jsonify({"status": "ok", "app": "MediKiosk"})


@app.get("/api/patients")
def get_patients():
    conn = connect_db()
    rows = conn.execute("SELECT payload FROM patients ORDER BY created_at DESC").fetchall()
    conn.close()
    return jsonify([json.loads(row["payload"]) for row in rows])


@app.post("/api/patients")
def save_patient():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data.get("name"):
        return jsonify({"error": "A patient name is required."}), 400
    patient_id = str(data.get("id") or int(datetime.now(timezone.utc).timestamp() * 1000))
    data["id"] = int(patient_id) if patient_id.isdigit() else patient_id
    created_at = str(data.get("createdAt") or int(datetime.now(timezone.utc).timestamp() * 1000))
    conn = connect_db()
    conn.execute(
        "INSERT INTO patients (id, created_at, payload) VALUES (?, ?, ?) "
        "ON CONFLICT(id) DO UPDATE SET created_at=excluded.created_at, payload=excluded.payload",
        (patient_id, created_at, json.dumps(data, ensure_ascii=False))
    )
    conn.commit()
    conn.close()
    return jsonify(data), 201


@app.delete("/api/patients/<patient_id>")
def delete_patient(patient_id):
    conn = connect_db()
    conn.execute("DELETE FROM patients WHERE id = ?", (str(patient_id),))
    conn.commit()
    conn.close()
    return jsonify({"deleted": patient_id})


@app.delete("/api/patients")
def clear_patients():
    conn = connect_db()
    conn.execute("DELETE FROM patients")
    conn.commit()
    conn.close()
    return jsonify({"cleared": True})


init_db()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8501, debug=False)
