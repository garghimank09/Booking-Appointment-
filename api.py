from flask import Flask, request, jsonify
from flask_cors import CORS
from database.database import Session
from models.patient_model import Patient
from models.appointment_model import Appointment
from google_api.calendar_service import create_event
from datetime import datetime

app = Flask(__name__)
# Configure CORS to allow requests from frontend
CORS(app, resources={
    r"/api/*": {
        "origins": ["http://localhost:3000", "http://127.0.0.1:3000"],
        "methods": ["GET", "POST", "PUT", "DELETE", "OPTIONS"],
        "allow_headers": ["Content-Type", "Authorization"]
    }
})

@app.route('/api/patients', methods=['POST'])
def register_patient():
    session = Session()
    try:
        data = request.json
        patient = Patient(
            name=data['name'],
            phone=data['phone'],
            email=data.get('email', ''),
            age=data.get('age', ''),
            gender=data.get('gender', ''),
            city=data.get('city', '')
        )
        session.add(patient)
        session.commit()
        return jsonify({
            'success': True,
            'message': 'Patient registered successfully',
            'patient': {
                'id': patient.id,
                'name': patient.name,
                'phone': patient.phone,
                'email': patient.email,
                'age': patient.age,
                'gender': patient.gender,
                'city': patient.city
            }
        }), 201
    except Exception as e:
        session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 400
    finally:
        session.close()

@app.route('/api/patients/phone/<phone>', methods=['GET'])
def get_patient_by_phone(phone):
    session = Session()
    try:
        patient = session.query(Patient).filter_by(phone=phone).first()
        if patient:
            return jsonify({
                'success': True,
                'patient': {
                    'id': patient.id,
                    'name': patient.name,
                    'phone': patient.phone,
                    'email': patient.email,
                    'age': patient.age,
                    'gender': patient.gender,
                    'city': patient.city
                }
            }), 200
        else:
            return jsonify({'success': False, 'message': 'Patient not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        session.close()

@app.route('/api/patients/<int:patient_id>', methods=['GET'])
def get_patient(patient_id):
    session = Session()
    try:
        patient = session.query(Patient).filter_by(id=patient_id).first()
        if patient:
            return jsonify({
                'success': True,
                'patient': {
                    'id': patient.id,
                    'name': patient.name,
                    'phone': patient.phone,
                    'email': patient.email,
                    'age': patient.age,
                    'gender': patient.gender,
                    'city': patient.city
                }
            }), 200
        else:
            return jsonify({'success': False, 'message': 'Patient not found'}), 404
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        session.close()

@app.route('/api/appointments', methods=['POST'])
def book_appointment():
    session = Session()
    try:
        data = request.json
        
        # Validate date format
        try:
            datetime.strptime(data['date'], "%Y-%m-%d")
        except ValueError:
            return jsonify({'success': False, 'message': 'Invalid date format. Use YYYY-MM-DD'}), 400
        
        # Validate time format
        try:
            datetime.strptime(data['start_time'], "%H:%M")
            datetime.strptime(data['end_time'], "%H:%M")
        except ValueError:
            return jsonify({'success': False, 'message': 'Invalid time format. Use HH:MM (24-hour)'}), 400
        
        # Get or create patient
        patient = session.query(Patient).filter_by(phone=data['phone']).first()
        if not patient:
            # Auto-register patient if not found
            patient = Patient(
                name=data.get('name', 'Unknown'),
                phone=data['phone'],
                email=data.get('email', ''),
                age=data.get('age', ''),
                gender=data.get('gender', ''),
                city=data.get('city', '')
            )
            session.add(patient)
            session.commit()
        
        # Create Google Calendar event
        summary = f"Appointment for {patient.name} with Dr. {data['doctor_name']}"
        description = f"Patient: {patient.name}\nPhone: {patient.phone}\nDepartment: {data['department']}"
        
        try:
            calendar_link = create_event(
                summary, 
                description, 
                data['date'], 
                data['start_time'], 
                data['end_time']
            )
        except Exception as e:
            calendar_link = None
            print(f"Calendar error: {e}")
        
        # Create appointment record
        appointment = Appointment(
            patient_id=patient.id,
            doctor_name=data['doctor_name'],
            department=data['department'],
            date=data['date'],
            time=data['start_time']
        )
        session.add(appointment)
        session.commit()
        
        return jsonify({
            'success': True,
            'message': 'Appointment booked successfully',
            'appointment': {
                'id': appointment.id,
                'patient_id': appointment.patient_id,
                'doctor_name': appointment.doctor_name,
                'department': appointment.department,
                'date': appointment.date,
                'time': appointment.time
            },
            'calendar_link': calendar_link
        }), 201
    except Exception as e:
        session.rollback()
        return jsonify({'success': False, 'message': str(e)}), 400
    finally:
        session.close()

@app.route('/api/appointments/patient/<int:patient_id>', methods=['GET'])
def get_appointments_by_patient(patient_id):
    session = Session()
    try:
        appointments = session.query(Appointment).filter_by(patient_id=patient_id).all()
        return jsonify({
            'success': True,
            'appointments': [{
                'id': a.id,
                'patient_id': a.patient_id,
                'doctor_name': a.doctor_name,
                'department': a.department,
                'date': a.date,
                'time': a.time
            } for a in appointments]
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        session.close()

@app.route('/api/appointments/phone/<phone>', methods=['GET'])
def get_appointments_by_phone(phone):
    session = Session()
    try:
        patient = session.query(Patient).filter_by(phone=phone).first()
        if not patient:
            return jsonify({'success': False, 'message': 'Patient not found'}), 404
        
        appointments = session.query(Appointment).filter_by(patient_id=patient.id).all()
        return jsonify({
            'success': True,
            'appointments': [{
                'id': a.id,
                'patient_id': a.patient_id,
                'doctor_name': a.doctor_name,
                'department': a.department,
                'date': a.date,
                'time': a.time
            } for a in appointments]
        }), 200
    except Exception as e:
        return jsonify({'success': False, 'message': str(e)}), 500
    finally:
        session.close()

@app.route('/api/health', methods=['GET'])
def health_check():
    return jsonify({'status': 'healthy'}), 200

if __name__ == '__main__':
    print("=" * 50)
    print("Starting Flask API Server...")
    print("Backend will be available at: http://localhost:5000")
    print("API Health Check: http://localhost:5000/api/health")
    print("=" * 50)
    try:
        app.run(debug=True, port=5000, host='127.0.0.1')
    except Exception as e:
        print(f"Error starting server: {e}")
        import traceback
        traceback.print_exc()

