#!/usr/bin/env python
"""Test script to verify backend can start"""
import sys
import traceback

try:
    print("Testing imports...")
    from flask import Flask
    from flask_cors import CORS
    from database.database import Session
    from models.patient_model import Patient
    from models.appointment_model import Appointment
    print("✅ All imports successful!")
    
    print("\nTesting Flask app creation...")
    app = Flask(__name__)
    CORS(app)
    print("✅ Flask app created successfully!")
    
    print("\nTesting database connection...")
    session = Session()
    print("✅ Database session created successfully!")
    session.close()
    
    print("\n✅ All tests passed! Backend should work.")
    print("\nStarting API server...")
    print("=" * 50)
    
    # Now import and run the actual API
    from api import app
    app.run(debug=True, port=5000, host='127.0.0.1')
    
except Exception as e:
    print(f"\n❌ Error occurred: {e}")
    print("\nFull traceback:")
    traceback.print_exc()
    sys.exit(1)

