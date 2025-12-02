"""
Database migration script to fix appointments table schema.
Changes patient_name to patient_id
"""
import sqlite3
from sqlalchemy import create_engine, text
from database.database import engine, Session
from models.patient_model import Patient
from models.appointment_model import Appointment

def migrate_database():
    """Migrate appointments table from patient_name to patient_id"""
    print("=" * 50)
    print("Starting database migration...")
    print("=" * 50)
    
    # Connect to SQLite directly for schema changes
    conn = sqlite3.connect('appointments.db')
    cursor = conn.cursor()
    
    try:
        # Check current schema
        cursor.execute("PRAGMA table_info(appointments)")
        columns = [row[1] for row in cursor.fetchall()]
        print(f"\nCurrent columns: {columns}")
        
        # Check if patient_name exists and patient_id doesn't
        has_patient_name = 'patient_name' in columns
        has_patient_id = 'patient_id' in columns
        
        if has_patient_id and not has_patient_name:
            print("\n[OK] Database schema is already correct!")
            return
        
        if not has_patient_name:
            print("\n[WARN] Neither patient_name nor patient_id found. Creating fresh table...")
            # Drop and recreate
            cursor.execute("DROP TABLE IF EXISTS appointments")
            conn.commit()
            print("[OK] Dropped old appointments table")
            
            # Recreate using SQLAlchemy
            from models.appointment_model import Base
            Base.metadata.create_all(engine)
            print("[OK] Created new appointments table with correct schema")
            return
        
        # Check if there's existing data
        cursor.execute("SELECT COUNT(*) FROM appointments")
        count = cursor.fetchone()[0]
        print(f"\nFound {count} existing appointments")
        
        if count > 0:
            print("\n[WARN] Existing data found. Attempting to migrate...")
            # Get all appointments with patient_name
            cursor.execute("SELECT id, patient_name, doctor_name, department, date, time FROM appointments")
            appointments = cursor.fetchall()
            
            # Create a new table with correct schema
            cursor.execute("""
                CREATE TABLE appointments_new (
                    id INTEGER PRIMARY KEY,
                    patient_id INTEGER,
                    doctor_name VARCHAR,
                    department VARCHAR,
                    date VARCHAR,
                    time VARCHAR,
                    FOREIGN KEY(patient_id) REFERENCES patients(id)
                )
            """)
            
            # Try to map patient_name to patient_id
            session = Session()
            migrated = 0
            failed = 0
            
            for appt_id, patient_name, doctor_name, dept, date, time in appointments:
                # Try to find patient by name
                patient = session.query(Patient).filter_by(name=patient_name).first()
                if patient:
                    cursor.execute("""
                        INSERT INTO appointments_new (id, patient_id, doctor_name, department, date, time)
                        VALUES (?, ?, ?, ?, ?, ?)
                    """, (appt_id, patient.id, doctor_name, dept, date, time))
                    migrated += 1
                else:
                    print(f"[WARN] Could not find patient '{patient_name}' for appointment {appt_id}")
                    failed += 1
            
            session.close()
            conn.commit()
            
            print(f"\n[OK] Migrated {migrated} appointments")
            if failed > 0:
                print(f"[WARN] {failed} appointments could not be migrated (patient not found)")
            
            # Drop old table and rename new one
            cursor.execute("DROP TABLE appointments")
            cursor.execute("ALTER TABLE appointments_new RENAME TO appointments")
            conn.commit()
            print("[OK] Schema migration complete!")
        else:
            # No data, just recreate the table
            print("\nNo existing data. Recreating table...")
            cursor.execute("DROP TABLE appointments")
            conn.commit()
            
            # Recreate using SQLAlchemy
            from models.appointment_model import Base
            Base.metadata.create_all(engine)
            print("[OK] Created new appointments table with correct schema")
        
        print("\n" + "=" * 50)
        print("[OK] Migration completed successfully!")
        print("=" * 50)
        
    except Exception as e:
        print(f"\n[ERROR] Error during migration: {e}")
        import traceback
        traceback.print_exc()
        conn.rollback()
    finally:
        conn.close()

if __name__ == "__main__":
    migrate_database()

