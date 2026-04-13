from flask import Flask, render_template, request, jsonify, session
import json
import csv
import os
from datetime import datetime
import random

app = Flask(__name__)
app.secret_key = 'ashacare-secret-2024'

# ───────────────────────────────────────────────
# DATASET LOADER
# ───────────────────────────────────────────────
DATA_FILE = os.path.join(os.path.dirname(__file__), 'data', 'patients.csv')

def load_patients():
    patients = []
    if not os.path.exists(DATA_FILE):
        return get_default_patients()
    with open(DATA_FILE, newline='', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            row['age']    = int(row['age'])
            row['week']   = int(row['week'])
            row['hb']     = float(row['hb'])
            row['weight'] = int(row['weight'])
            row['vaccines'] = json.loads(row['vaccines'])
            patients.append(row)
    return patients

def save_patients(patients):
    fieldnames = ['name','age','village','week','trimester','bp','hb','weight','risk','vaccines']
    with open(DATA_FILE, 'w', newline='', encoding='utf-8') as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        for p in patients:
            row = dict(p)
            row['vaccines'] = json.dumps(row['vaccines'])
            writer.writerow(row)

def get_default_patients():
    return [
        {
            'name': 'Priya Sharma', 'age': 24, 'village': 'Khed', 'week': 32,
            'trimester': '3rd', 'bp': '150/95', 'hb': 8.2, 'weight': 62, 'risk': 'high',
            'vaccines': [
                {'name': 'TT Dose 1',  'status': 'done',    'when': 'Week 16'},
                {'name': 'TT Dose 2',  'status': 'done',    'when': 'Week 20'},
                {'name': 'TT Booster', 'status': 'due',     'when': 'Due this week'},
                {'name': 'Hepatitis B','status': 'overdue', 'when': '2 weeks overdue'},
            ]
        },
        {
            'name': 'Kavita Devi', 'age': 28, 'village': 'Rajgurunagar', 'week': 18,
            'trimester': '2nd', 'bp': '118/76', 'hb': 11.5, 'weight': 58, 'risk': 'low',
            'vaccines': [
                {'name': 'TT Dose 1',  'status': 'done', 'when': 'Week 8'},
                {'name': 'TT Dose 2',  'status': 'due',  'when': 'Due in 2 weeks'},
                {'name': 'Hepatitis B','status': 'due',  'when': 'Due next month'},
            ]
        },
        {
            'name': 'Anita Patil', 'age': 19, 'village': 'Talegaon', 'week': 8,
            'trimester': '1st', 'bp': '130/88', 'hb': 9.8, 'weight': 48, 'risk': 'medium',
            'vaccines': [
                {'name': 'TT Dose 1', 'status': 'due',  'when': 'Due this month'},
                {'name': 'Rubella',   'status': 'done', 'when': 'Pre-pregnancy'},
            ]
        },
        {
            'name': 'Meena Jadhav', 'age': 31, 'village': 'Chakan', 'week': 36,
            'trimester': '3rd', 'bp': '145/92', 'hb': 7.6, 'weight': 70, 'risk': 'high',
            'vaccines': [
                {'name': 'TT Dose 1',  'status': 'done',    'when': 'Week 12'},
                {'name': 'TT Dose 2',  'status': 'done',    'when': 'Week 16'},
                {'name': 'TT Booster', 'status': 'overdue', 'when': '1 week overdue'},
            ]
        },
        {
            'name': 'Rekha Shinde', 'age': 26, 'village': 'Manchar', 'week': 22,
            'trimester': '2nd', 'bp': '120/78', 'hb': 12.1, 'weight': 55, 'risk': 'low',
            'vaccines': [
                {'name': 'TT Dose 1',  'status': 'done', 'when': 'Week 10'},
                {'name': 'TT Dose 2',  'status': 'done', 'when': 'Week 14'},
                {'name': 'Hepatitis B','status': 'due',  'when': 'Due in 3 weeks'},
            ]
        },
        {
            'name': 'Sunita Gaikwad', 'age': 22, 'village': 'Shirur', 'week': 14,
            'trimester': '2nd', 'bp': '125/82', 'hb': 9.1, 'weight': 52, 'risk': 'medium',
            'vaccines': [
                {'name': 'TT Dose 1', 'status': 'done', 'when': 'Week 6'},
                {'name': 'TT Dose 2', 'status': 'due',  'when': 'Due this week'},
            ]
        },
        {
            'name': 'Lalita Bai', 'age': 17, 'village': 'Narayangaon', 'week': 10,
            'trimester': '1st', 'bp': '155/100', 'hb': 7.0, 'weight': 42, 'risk': 'high',
            'vaccines': [
                {'name': 'TT Dose 1', 'status': 'due',     'when': 'Immediate'},
                {'name': 'Rubella',   'status': 'overdue', 'when': '3 weeks overdue'},
            ]
        },
        {
            'name': 'Vandana More', 'age': 33, 'village': 'Alandi', 'week': 25,
            'trimester': '2nd', 'bp': '122/80', 'hb': 11.8, 'weight': 65, 'risk': 'low',
            'vaccines': [
                {'name': 'TT Dose 1',  'status': 'done', 'when': 'Week 12'},
                {'name': 'TT Dose 2',  'status': 'done', 'when': 'Week 18'},
                {'name': 'Hepatitis B','status': 'due',  'when': 'Due in 1 week'},
            ]
        },
        {
            'name': 'Pooja Kamble', 'age': 25, 'village': 'Jejuri', 'week': 38,
            'trimester': '3rd', 'bp': '138/88', 'hb': 10.2, 'weight': 68, 'risk': 'medium',
            'vaccines': [
                {'name': 'TT Dose 1',  'status': 'done', 'when': 'Week 10'},
                {'name': 'TT Dose 2',  'status': 'done', 'when': 'Week 16'},
                {'name': 'TT Booster', 'status': 'due',  'when': 'Overdue by 3 days'},
            ]
        },
        {
            'name': 'Nisha Yadav', 'age': 29, 'village': 'Saswad', 'week': 6,
            'trimester': '1st', 'bp': '116/74', 'hb': 12.5, 'weight': 53, 'risk': 'low',
            'vaccines': [
                {'name': 'TT Dose 1', 'status': 'due', 'when': 'Schedule in Week 8'},
            ]
        },
        {
            'name': 'Geeta Singh', 'age': 36, 'village': 'Bhor', 'week': 30,
            'trimester': '3rd', 'bp': '148/96', 'hb': 8.9, 'weight': 74, 'risk': 'high',
            'vaccines': [
                {'name': 'TT Dose 1',  'status': 'done',    'when': 'Week 14'},
                {'name': 'TT Dose 2',  'status': 'done',    'when': 'Week 20'},
                {'name': 'TT Booster', 'status': 'overdue', 'when': '2 weeks overdue'},
                {'name': 'Hepatitis B','status': 'due',     'when': 'Schedule urgently'},
            ]
        },
        {
            'name': 'Sarika Pawar', 'age': 23, 'village': 'Velhe', 'week': 20,
            'trimester': '2nd', 'bp': '119/77', 'hb': 11.0, 'weight': 56, 'risk': 'low',
            'vaccines': [
                {'name': 'TT Dose 1',  'status': 'done', 'when': 'Week 8'},
                {'name': 'TT Dose 2',  'status': 'due',  'when': 'Due this month'},
                {'name': 'Hepatitis B','status': 'due',  'when': 'Due next month'},
            ]
        },
    ]

def assess_risk(bp, hb, age, week):
    try:
        sys_bp = int(str(bp).split('/')[0])
    except:
        sys_bp = 120
    if sys_bp > 140 or hb < 8 or age < 18 or age > 35:
        return 'high'
    elif sys_bp > 130 or hb < 10 or age < 20:
        return 'medium'
    return 'low'

# ───────────────────────────────────────────────
# ROUTES
# ───────────────────────────────────────────────
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()
    worker_id = data.get('id', '').strip()
    password  = data.get('password', '').strip()
    if not worker_id or not password:
        return jsonify({'success': False, 'error': 'Please fill in all fields'})
    name = data.get('name', 'ASHA Worker')
    session['worker'] = {'name': name, 'id': worker_id, 'district': data.get('district', 'Pune')}
    return jsonify({'success': True, 'worker': session['worker']})

@app.route('/api/patients', methods=['GET'])
def get_patients():
    patients = load_patients()
    return jsonify(patients)

@app.route('/api/patients', methods=['POST'])
def add_patient():
    data = request.get_json()
    name    = data.get('name', '').strip()
    age     = int(data.get('age', 0))
    village = data.get('village', '').strip()
    week    = int(data.get('week', 8))
    bp      = data.get('bp', '120/80')
    hb      = float(data.get('hb', 10))
    weight  = int(data.get('weight', 55))

    if not name or not age or not village:
        return jsonify({'success': False, 'error': 'Name, age, and village are required'})

    risk      = assess_risk(bp, hb, age, week)
    trimester = '1st' if week <= 12 else '2nd' if week <= 27 else '3rd'

    new_patient = {
        'name': name, 'age': age, 'village': village,
        'week': week, 'trimester': trimester, 'bp': bp,
        'hb': hb, 'weight': weight, 'risk': risk,
        'vaccines': [
            {'name': 'TT Dose 1',  'status': 'done' if week > 12 else 'due', 'when': 'Completed' if week > 12 else 'Due soon'},
            {'name': 'TT Dose 2',  'status': 'done' if week > 18 else 'due', 'when': 'Completed' if week > 18 else 'Due at Week 20'},
            {'name': 'Hepatitis B','status': 'due', 'when': 'Schedule with PHC'},
        ]
    }

    patients = load_patients()
    patients.insert(0, new_patient)
    save_patients(patients)
    return jsonify({'success': True, 'patient': new_patient, 'risk': risk})

@app.route('/api/stats', methods=['GET'])
def get_stats():
    patients = load_patients()
    total   = len(patients)
    at_risk = sum(1 for p in patients if p['risk'] in ('high', 'medium'))
    vax_due = sum(1 for p in patients
                  if any(v['status'] in ('due', 'overdue') for v in p['vaccines']))
    return jsonify({'total': total, 'at_risk': at_risk, 'vax_due': vax_due})

@app.route('/api/ai', methods=['POST'])
def ai_query():
    """Proxy to Anthropic API — keeps API key server-side."""
    import urllib.request, urllib.error
    data     = request.get_json()
    question = data.get('question', '')
    patient  = data.get('patient', {})

    prompt = (
        f"You are a medical assistant helping an ASHA (Accredited Social Health Activist) worker in rural India. "
        f"Patient details — Name: {patient.get('name')}, Age: {patient.get('age')}, "
        f"Week: {patient.get('week')}, BP: {patient.get('bp')}, Hb: {patient.get('hb')} g/dL, "
        f"Weight: {patient.get('weight')} kg, Risk: {patient.get('risk')}. "
        f"The worker asks: \"{question}\". "
        f"Give a concise, practical answer in 2-4 sentences with actionable advice."
    )

    # Fallback responses (used when no API key is set)
    fallbacks = [
        "Based on this patient's vitals, increase antenatal check-up frequency to every 2 weeks. Watch for preeclampsia signs: severe headache, visual changes, and swelling.",
        "The haemoglobin indicates anaemia. Ensure daily Iron-Folic Acid supplementation and dietary counselling focusing on green leafy vegetables and lentils.",
        "BP readings suggest close monitoring. Advise reduced salt intake, adequate rest, and immediate return if BP exceeds 160/110.",
        "Overdue vaccines need urgent catch-up. Coordinate with the nearest PHC for immunization as soon as possible.",
    ]

    api_key = os.environ.get('ANTHROPIC_API_KEY', '')
    if not api_key:
        return jsonify({'response': random.choice(fallbacks)})

    try:
        payload = json.dumps({
            'model': 'claude-sonnet-4-20250514',
            'max_tokens': 300,
            'messages': [{'role': 'user', 'content': prompt}]
        }).encode('utf-8')

        req = urllib.request.Request(
            'https://api.anthropic.com/v1/messages',
            data=payload,
            headers={
                'Content-Type': 'application/json',
                'x-api-key': api_key,
                'anthropic-version': '2023-06-01'
            }
        )
        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read().decode('utf-8'))
            text = ''.join(c.get('text', '') for c in result.get('content', []))
            return jsonify({'response': text or random.choice(fallbacks)})
    except Exception as e:
        return jsonify({'response': random.choice(fallbacks)})

@app.route('/api/hospitals', methods=['GET'])
def get_hospitals():
    risk = request.args.get('risk', 'medium')
    hospitals = {
        'high': [
            {'name': 'Sassoon General Hospital', 'dist': '3.2 km away', 'phone': '02026127301'},
            {'name': 'KEM Hospital Pune',         'dist': '5.8 km away', 'phone': '02026128000'},
            {'name': 'Jehangir Hospital',          'dist': '6.1 km away', 'phone': '02066810000'},
        ],
        'medium': [
            {'name': 'District Hospital Pune', 'dist': '2.1 km away', 'phone': '02025512345'},
            {'name': 'PHC Khed',               'dist': '0.8 km away', 'phone': '02135278900'},
        ]
    }
    return jsonify(hospitals.get(risk, hospitals['medium']))

if __name__ == '__main__':
    # Create data directory and seed CSV on first run
    os.makedirs('data', exist_ok=True)
    if not os.path.exists(DATA_FILE):
        save_patients(get_default_patients())
        print("✅ Seeded patients.csv with 12 sample records")
    print("🌿 AshaCare server running → http://127.0.0.1:5000")
    app.run(debug=True, port=5000)
