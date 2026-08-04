# Hospital Appointment System 🏥

A Flask web application for booking and managing hospital appointments.

## Features

- Book an appointment by choosing a doctor, date and time
- Available time slots are fetched live (`/api/available_slots`) and exclude already-booked and past slots
- View / delete all appointments
- Add new doctors
- SQLite storage, auto-created on first run

## Tech Stack

- Python, Flask
- SQLite3
- Vanilla JS + custom CSS (no frontend framework)

## Getting Started

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

The app starts on `http://127.0.0.1:5000`. Data is stored in `database.sqlite3`, created automatically on first run with a few seeded doctors.

## License

MIT
