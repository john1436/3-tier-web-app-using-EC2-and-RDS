from flask import Flask, request, jsonify
import os, psycopg2

DB_HOST = os.environ["DB_HOST"]
DB_NAME = os.environ["DB_NAME"]
DB_USER = os.environ["DB_USER"]
DB_PASS = os.environ["DB_PASS"]

def get_conn():
    return psycopg2.connect(host=DB_HOST, dbname=DB_NAME, user=DB_USER, password=DB_PASS)

def ensure_table():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("""
        CREATE TABLE IF NOT EXISTS names (
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL,
            created_at TIMESTAMPTZ DEFAULT NOW()
        );
    """)
    conn.commit()
    cur.close()
    conn.close()

app = Flask(__name__)
ensure_table()

@app.route("/api/names", methods=["POST"])
def add_name():
    data = request.get_json() or {}
    name = (data.get("name") or "").strip()
    if not name:
        return jsonify({"error":"name required"}), 400
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("INSERT INTO names (name) VALUES (%s) RETURNING id;", (name,))
    new_id = cur.fetchone()[0]
    conn.commit()
    cur.close(); conn.close()
    return jsonify({"id": new_id, "name": name})

@app.route("/api/names", methods=["GET"])
def list_names():
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("SELECT id, name, created_at FROM names ORDER BY id DESC LIMIT 50;")
    rows = cur.fetchall()
    cur.close(); conn.close()
    return jsonify([{"id": r[0], "name": r[1], "created_at": r[2].isoformat()} for r in rows])

@app.route("/api/health")
def health():
    return "ok"

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
