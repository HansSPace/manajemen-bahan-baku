from flask import Flask, render_template, request, jsonify
import json, os
from datetime import datetime

app = Flask(__name__)
DATA_FILE = "data.json"

# ── Load / Save ──────────────────────────────────────────────
def load():
    if os.path.exists(DATA_FILE):
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {
        "masuk":  {b: [] for b in ["Pasir","Semen","Obat","Batu","FlyAsh"]},
        "keluar": {b: [] for b in ["Pasir","Semen","Obat","Batu","FlyAsh"]},
    }

def save(data):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

# ── Routes ───────────────────────────────────────────────────
@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/data", methods=["GET"])
def get_data():
    return jsonify(load())

@app.route("/api/masuk", methods=["POST"])
def tambah_masuk():
    d = load()
    body = request.json
    jenis = body.get("jenis")
    if jenis not in d["masuk"]:
        return jsonify({"ok": False, "msg": "Jenis tidak valid"}), 400
    body["id"] = int(datetime.now().timestamp() * 1000)
    d["masuk"][jenis].append(body)
    save(d)
    return jsonify({"ok": True})

@app.route("/api/masuk/<jenis>/<int:id>", methods=["DELETE"])
def hapus_masuk(jenis, id):
    d = load()
    d["masuk"][jenis] = [r for r in d["masuk"][jenis] if r["id"] != id]
    save(d)
    return jsonify({"ok": True})

@app.route("/api/keluar", methods=["POST"])
def tambah_keluar():
    d = load()
    body = request.json
    jenis = body.get("jenis")
    if jenis not in d["keluar"]:
        return jsonify({"ok": False, "msg": "Jenis tidak valid"}), 400
    body["id"] = int(datetime.now().timestamp() * 1000)
    d["keluar"][jenis].append(body)
    save(d)
    return jsonify({"ok": True})

@app.route("/api/keluar/<jenis>/<int:id>", methods=["DELETE"])
def hapus_keluar(jenis, id):
    d = load()
    d["keluar"][jenis] = [r for r in d["keluar"][jenis] if r["id"] != id]
    save(d)
    return jsonify({"ok": True})

if __name__ == "__main__":
    app.run(debug=True)