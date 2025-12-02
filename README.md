# Appointment Booking System

A modern web application for booking medical appointments with support for English and Hindi languages. The system integrates with Google Calendar and provides a beautiful, user-friendly interface.

## Features

- 🌐 **Bilingual Support**: English and Hindi language support
- 📅 **Appointment Booking**: Easy appointment booking with Google Calendar integration
- 👤 **Patient Management**: Register and manage patient information
- 📋 **Appointment History**: View appointment history by phone number
- 🎨 **Modern UI**: Beautiful, responsive design with Tailwind CSS
- 🔄 **REST API**: Flask-based REST API backend

## Project Structure

```
booking main/
├── api.py                 # Flask REST API server
├── main.py                # Original bot entry point
├── frontend/              # React frontend application
│   ├── src/
│   │   ├── components/   # React components
│   │   ├── pages/        # Page components
│   │   ├── locales/      # Translation files (en.json, hi.json)
│   │   └── i18n.js       # i18n configuration
│   └── package.json
├── bot/                   # Original bot implementation
├── database/              # Database configuration
├── models/                # SQLAlchemy models
└── google_api/            # Google Calendar integration
```

## Setup Instructions

### Prerequisites

- Python 3.8+
- Node.js 16+ and npm
- Google Calendar API credentials (credentials.json in credentials folder)

### Quick Start (Windows)

**Option 1: Start both servers at once**
```bash
start_all.bat
```
This will open two separate command windows - one for the backend and one for the frontend.

**Option 2: Start servers separately**
```bash
# Terminal 1 - Backend
start_backend.bat
# or
python api.py

# Terminal 2 - Frontend
start_frontend.bat
# or
cd frontend
npm run dev
```

### Manual Setup

#### Backend Setup

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

2. Make sure you have `credentials/credentials.json` for Google Calendar API access.

3. Run the Flask API server:
```bash
python api.py
```

The API will run on `http://localhost:5000`

#### Frontend Setup

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
```

3. Start the development server:
```bash
npm run dev
```

The frontend will run on `http://localhost:3000`

## Usage

1. **Start the backend**: Run `python api.py` in the root directory (or use `start_backend.bat`)
2. **Start the frontend**: Run `npm run dev` in the `frontend` directory (or use `start_frontend.bat`)
3. **Open browser**: Navigate to `http://localhost:3000`
4. **Check connection**: The frontend will show a connection status indicator at the top
5. **Switch language**: Use the language switcher in the navbar to toggle between English and Hindi

### Connection Status

The frontend includes a backend connection status indicator that:
- Shows ✅ when connected successfully
- Shows ⚠️ with error message if the backend is not running
- Automatically checks connection every 5 seconds

## API Endpoints

- `POST /api/patients` - Register a new patient
- `GET /api/patients/phone/<phone>` - Get patient by phone number
- `GET /api/patients/<id>` - Get patient by ID
- `POST /api/appointments` - Book an appointment
- `GET /api/appointments/phone/<phone>` - Get appointments by phone number
- `GET /api/appointments/patient/<id>` - Get appointments by patient ID
- `GET /api/health` - Health check endpoint

## Technologies Used

### Backend
- Flask - Web framework
- SQLAlchemy - ORM
- Google Calendar API - Calendar integration

### Frontend
- React - UI framework
- React Router - Routing
- i18next - Internationalization
- Tailwind CSS - Styling
- Vite - Build tool
- Axios - HTTP client

## Language Support

The application supports two languages:
- **English (en)**: Default language
- **Hindi (hi)**: Full translation support

All UI text, forms, and messages are translated. Users can switch languages using the language switcher in the navigation bar.

## Notes

- The frontend is configured to proxy API requests to `http://localhost:5000`
- Make sure both servers are running for the application to work properly
- Google Calendar integration requires proper OAuth setup

