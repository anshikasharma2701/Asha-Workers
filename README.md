# 🌿 AshaCare — Python Flask Application

ASHA Worker Health Platform · National Health Mission, India

## 📁 Project Structure

```
ashacare/
├── app.py               ← Flask backend (Python)
├── requirements.txt     ← Python dependencies
├── README.md
├── templates/
│   └── index.html       ← Full UI (same design as original)
└── data/
    └── patients.csv     ← Patient dataset (auto-created on first run)
```

## 🚀 Quick Start

### 1. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the app
```bash
python app.py
```

### 3. Open in browser
```
http://127.0.0.1:5000
```

Login with **any Worker ID and password** (demo mode).

---

## 🤖 AI Assistant (Optional)

The AI Health Assistant uses Claude (Anthropic API).  
To enable real AI responses, set your API key:

**Windows:**
```cmd
set ANTHROPIC_API_KEY=your_key_here
python app.py
```

**Mac/Linux:**
```bash
export ANTHROPIC_API_KEY=your_key_here
python app.py
```

Without a key, the app uses smart fallback responses automatically.

---

## 📊 Dataset

`data/patients.csv` is auto-generated with **12 sample patients** on first run.  
New patients added via the UI are saved to this CSV instantly.

### CSV Columns:
| Column    | Description                          |
|-----------|--------------------------------------|
| name      | Patient full name                    |
| age       | Age in years                         |
| village   | Village / ward name                  |
| week      | Pregnancy week (1–40)                |
| trimester | 1st / 2nd / 3rd                      |
| bp        | Blood pressure (systolic/diastolic)  |
| hb        | Haemoglobin in g/dL                  |
| weight    | Weight in kg                         |
| risk      | Auto-assessed: high / medium / low   |
| vaccines  | JSON list of vaccine records         |

### Risk Assessment Logic (Python):
- **High Risk**: BP > 140, Hb < 8, Age < 18 or > 35
- **Medium Risk**: BP > 130, Hb < 10, Age < 20
- **Low Risk**: All vitals within normal range

---

## 🛠️ API Endpoints

| Method | Endpoint         | Description                     |
|--------|------------------|---------------------------------|
| GET    | `/`              | Main application UI             |
| POST   | `/api/login`     | Login / Sign Up                 |
| GET    | `/api/patients`  | Fetch all patients from CSV     |
| POST   | `/api/patients`  | Add new patient (saved to CSV)  |
| GET    | `/api/stats`     | Dashboard statistics            |
| POST   | `/api/ai`        | AI health assistant query       |
| GET    | `/api/hospitals` | Nearby hospitals by risk level  |

---

## ✨ Features

- 🔐 Login & Sign Up screen
- 📊 Dashboard with live stats from CSV
- 🔍 Search & filter patients (All / High Risk / Medium / Safe / Vaccine Due)
- 👩 Patient detail with vitals, vaccines, progress bar
- 🤖 AI Health Assistant (Claude-powered)
- 🏥 Nearby hospital suggestions for at-risk patients
- ➕ Add patients with automatic risk assessment
- 💾 Persistent CSV storage — data survives restarts

---

*Built with Flask · Powered by Anthropic Claude · NHM India*
