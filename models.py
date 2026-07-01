import sqlite3

DATABASE_PATH = 'medical_system.db'

def create_db():
    conn = sqlite3.connect(DATABASE_PATH)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patients (
            patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            diagnosis TEXT NOT NULL,
            treatment TEXT NOT NULL,
            admission_date DATETIME DEFAULT CURRENT_TIMESTAMP
        )
    ''')
    conn.commit()
    
    # Check if empty, insert some realistic seed data
    cursor.execute('SELECT COUNT(*) FROM patients')
    if cursor.fetchone()[0] == 0:
        seed_data = [
            ('John Doe', 45, 'Male', 'Hypertension', 'Lisinopril 10mg daily, Sodium restriction', '2026-06-15 08:30:00'),
            ('Jane Smith', 32, 'Female', 'Diabetes Type 2', 'Metformin 500mg BID, Diet control & exercise', '2026-06-18 10:15:00'),
            ('Robert Johnson', 68, 'Male', 'Coronary Disease', 'Atorvastatin 40mg daily, Aspirin 81mg', '2026-06-20 14:00:00'),
            ('Emily Davis', 24, 'Female', 'Asthma', 'Albuterol inhaler PRN, Budesonide twice daily', '2026-06-22 09:45:00'),
            ('Michael Brown', 57, 'Male', 'CKD Stage 3', 'Lisinopril 20mg, Low protein & low sodium diet', '2026-06-25 11:20:00'),
            ('Sarah Miller', 41, 'Female', 'Migraine', 'Sumatriptan 50mg PRN, Propranolol daily', '2026-06-28 16:30:00')
        ]
        cursor.executemany('''
            INSERT INTO patients (name, age, gender, diagnosis, treatment, admission_date)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', seed_data)
        conn.commit()
        
    return conn

def insert_patient(db, name, age, gender, diagnosis, treatment):
    cursor = db.cursor()
    cursor.execute('''
        INSERT INTO patients (name, age, gender, diagnosis, treatment)
        VALUES (?, ?, ?, ?, ?)
    ''', (name, age, gender, diagnosis, treatment))
    db.commit()

def fetch_all_patients(db):
    cursor = db.cursor()
    cursor.execute('SELECT * FROM patients ORDER BY patient_id DESC')
    return cursor.fetchall()

def update_patient_diagnosis(db, patient_id, new_diagnosis):
    cursor = db.cursor()
    cursor.execute('''
        UPDATE patients
        SET diagnosis = ?
        WHERE patient_id = ?
    ''', (new_diagnosis, patient_id))
    db.commit()

def delete_patient(db, patient_id):
    cursor = db.cursor()
    cursor.execute('''
        DELETE FROM patients
        WHERE patient_id = ?
    ''', (patient_id,))
    db.commit()

def analyze_patient_age(db):
    cursor = db.cursor()
    cursor.execute('SELECT AVG(age) FROM patients')
    res = cursor.fetchone()[0]
    return res if res is not None else 0.0

def analyze_diagnosis_count(db):
    cursor = db.cursor()
    cursor.execute('SELECT diagnosis, COUNT(*) FROM patients GROUP BY diagnosis ORDER BY COUNT(*) DESC')
    return cursor.fetchall()
