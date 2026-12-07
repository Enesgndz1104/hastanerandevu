🇬🇧 English | 🇹🇷 [Türkçe](#turkce)

# Hospital Appointment System 🏥

A Flask web application for booking and managing hospital appointments.

## Features

- Book an appointment by choosing a doctor, date and time
- Available time slots are fetched live (`/api/available_slots`) and exclude already-booked and past slots
- Working hours are 09:00–17:00 in 30-minute slots
- A doctor cannot be double-booked: the database enforces a `UNIQUE(doctor_id, date, time)` constraint
- View / delete all appointments
- Add new doctors
- SQLite storage, auto-created on first run

## Pages and Endpoints

| Route | Purpose |
|---|---|
| `/` | Booking form |
| `/appointments` | List and delete appointments |
| `/doctors` | List and add doctors |
| `/api/available_slots?doctor_id=&date=` | JSON list of free time slots |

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

> **Note:** this is a demo project. `app.py` ships with a placeholder `secret_key` and runs with `debug=True`. Set your own secret key and turn debug off before deploying anywhere public. There is no login system.

## License

MIT

---

<a id="turkce"></a>

# 🇹🇷 Türkçe — Hastane Randevu Sistemi 🏥

Hastane randevularını almak ve yönetmek için geliştirilmiş bir Flask web uygulaması.

## Özellikler

- Doktor, tarih ve saat seçerek randevu alma
- Boş saatler canlı olarak (`/api/available_slots`) getirilir; dolu ve geçmiş saatler listelenmez
- Çalışma saatleri 09:00–17:00, 30 dakikalık aralıklarla
- Aynı doktora aynı saatte iki randevu alınamaz: veritabanında `UNIQUE(doctor_id, date, time)` kısıtı vardır
- Tüm randevuları görüntüleme / silme
- Yeni doktor ekleme
- SQLite ile saklama; ilk çalıştırmada otomatik oluşturulur

## Sayfalar ve Uç Noktalar

| Adres | Amaç |
|---|---|
| `/` | Randevu formu |
| `/appointments` | Randevuları listeleme ve silme |
| `/doctors` | Doktorları listeleme ve ekleme |
| `/api/available_slots?doctor_id=&date=` | Boş saatlerin JSON listesi |

## Kullanılan Teknolojiler

- Python, Flask
- SQLite3
- Saf JavaScript + özel CSS (frontend framework yok)

## Kurulum

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Uygulama `http://127.0.0.1:5000` adresinde açılır. Veriler `database.sqlite3` dosyasında tutulur; ilk çalıştırmada birkaç örnek doktorla otomatik oluşturulur.

> **Not:** Bu bir demo projesidir. `app.py` içinde örnek bir `secret_key` vardır ve `debug=True` ile çalışır. Herkese açık bir yere yayınlamadan önce kendi gizli anahtarınızı belirleyin ve debug modunu kapatın. Giriş (login) sistemi yoktur.

## Lisans

MIT
