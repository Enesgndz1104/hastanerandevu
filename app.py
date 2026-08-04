from flask import Flask, render_template, request, redirect, url_for, jsonify, flash
import sqlite3, os
from datetime import datetime, timedelta

app = Flask(__name__)
app.secret_key = "change-this-in-production"

DB_PATH = os.path.join(os.path.dirname(__file__), "database.sqlite3")

def get_db():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()
    c.execute("""
        CREATE TABLE IF NOT EXISTS doctors (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            department TEXT NOT NULL
        )
    """)
    c.execute("""
        CREATE TABLE IF NOT EXISTS appointments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_name TEXT NOT NULL,
            email TEXT,
            phone TEXT,
            doctor_id INTEGER NOT NULL,
            date TEXT NOT NULL,     -- YYYY-MM-DD
            time TEXT NOT NULL,     -- HH:MM
            created_at TEXT NOT NULL,
            FOREIGN KEY (doctor_id) REFERENCES doctors(id),
            UNIQUE(doctor_id, date, time)
        )
    """)
    conn.commit()

    # Seed doctors if empty
    cur = conn.execute("SELECT COUNT(*) as cnt FROM doctors")
    if cur.fetchone()["cnt"] == 0:
        doctors = [
            ("Dr. Ayşe Yılmaz", "Kardiyoloji"),
            ("Dr. Mehmet Demir", "Dahiliye"),
            ("Dr. Elif Kaya", "Dermatoloji"),
            ("Dr. Can Öz", "Ortopedi"),
            ("Dr. Zeynep Çelik", "Nöroloji"),
        ]
        conn.executemany("INSERT INTO doctors(name, department) VALUES (?, ?)", doctors)
        conn.commit()
    conn.close()

@app.context_processor
def inject_current_year():
    return {"current_year": datetime.now().year}

def list_doctors():
    conn = get_db()
    rows = conn.execute("SELECT * FROM doctors ORDER BY department, name").fetchall()
    conn.close()
    return rows

@app.route("/")
def index():
    doctors = list_doctors()
    today = datetime.now().strftime("%Y-%m-%d")
    return render_template("index.html", doctors=doctors, today=today)

@app.route("/book", methods=["POST"])
def book():
    data = request.form
    patient_name = data.get("patient_name","").strip()
    email = data.get("email","").strip()
    phone = data.get("phone","").strip()
    doctor_id = data.get("doctor_id")
    date = data.get("date")
    time = data.get("time")

    if not patient_name or not doctor_id or not date or not time:
        flash("Lütfen zorunlu alanları doldurun.", "error")
        return redirect(url_for("index"))

    conn = get_db()
    try:
        conn.execute(
            "INSERT INTO appointments(patient_name,email,phone,doctor_id,date,time,created_at) VALUES (?,?,?,?,?,?,?)",
            (patient_name, email, phone, int(doctor_id), date, time, datetime.now().isoformat(timespec="seconds")),
        )
        conn.commit()
        flash("Randevunuz başarıyla oluşturuldu!", "success")
    except sqlite3.IntegrityError:
        flash("Seçtiğiniz saat dolu. Lütfen başka bir saat seçin.", "error")
    finally:
        conn.close()
    return redirect(url_for("index"))

@app.route("/appointments")
def appointments():
    conn = get_db()
    rows = conn.execute("""
        SELECT a.id, a.patient_name, a.email, a.phone, a.date, a.time, a.created_at,
               d.name AS doctor_name, d.department
        FROM appointments a
        JOIN doctors d ON d.id = a.doctor_id
        ORDER BY a.date, a.time
    """).fetchall()
    conn.close()
    return render_template("appointments.html", appointments=rows)

@app.route("/appointments/delete/<int:aid>", methods=["POST"])
def delete_appointment(aid):
    conn = get_db()
    conn.execute("DELETE FROM appointments WHERE id = ?", (aid,))
    conn.commit()
    conn.close()
    flash("Randevu silindi.", "success")
    return redirect(url_for("appointments"))

@app.route("/doctors", methods=["GET", "POST"])
def doctors():
    conn = get_db()
    if request.method == "POST":
        name = request.form.get("name","").strip()
        department = request.form.get("department","").strip()
        if name and department:
            conn.execute("INSERT INTO doctors(name, department) VALUES (?,?)", (name, department))
            conn.commit()
            flash("Doktor eklendi.", "success")
        else:
            flash("İsim ve bölüm zorunludur.", "error")
    rows = conn.execute("SELECT * FROM doctors ORDER BY department, name").fetchall()
    conn.close()
    return render_template("doctors.html", doctors=rows)

@app.route("/api/available_slots")
def api_available_slots():
    doctor_id = request.args.get("doctor_id", type=int)
    date = request.args.get("date")  # YYYY-MM-DD
    if not doctor_id or not date:
        return jsonify({"error": "doctor_id ve date zorunlu"}), 400

    # Define working hours
    start = datetime.strptime(date + " 09:00", "%Y-%m-%d %H:%M")
    end = datetime.strptime(date + " 17:00", "%Y-%m-%d %H:%M")
    step = timedelta(minutes=30)

    # existing bookings
    conn = get_db()
    rows = conn.execute(
        "SELECT time FROM appointments WHERE doctor_id=? AND date=?", (doctor_id, date)
    ).fetchall()
    booked = {r["time"] for r in rows}
    conn.close()

    slots = []
    t = start
    now = datetime.now()
    while t <= end:
        hhmm = t.strftime("%H:%M")
        # if the date is today, don't allow past times
        is_past = (datetime.strptime(date, "%Y-%m-%d").date() == now.date()) and (t.time() <= now.time())
        if hhmm not in booked and not is_past:
            slots.append(hhmm)
        t += step

    return jsonify({"slots": slots})

init_db()

if __name__ == "__main__":
    app.run(debug=True)
