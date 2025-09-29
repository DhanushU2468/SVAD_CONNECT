# SVAD_CONNECT
>>>>>>> 6eecf390c7fce93d68e59e1c4960e27c91426d2b
=======
# SVAD Connect

## Project Overview
SVAD Connect is a comprehensive telemedicine platform designed for user consultations via an interactive booth UI. It integrates hardware/IoT sensors for vital signs, cloud-based video preprocessing and analysis using SVM (Support Vector Machines) for anomaly detection, a voice assistant powered by Google Dialogflow for natural language interactions, online/offline doctor consultations, nearest doctor retrieval based on geolocation, and ML/DL-based advice on medicines and treatments using random forests and PyTorch models.

The system flow:
- Users interact via high-graphics booth UI (Flutter-based).
- Hardware sensors feed data to the backend.
- Video uploads to cloud for SVM analysis.
- Voice queries handled by Dialogflow, fulfilled via backend webhook.
- Doctor matching: Online video calls (WebRTC/Twilio), offline nearest doctor retrieval.
- ML advice: PyTorch models served via API for treatment recommendations.

**Key Features**:
- High-graphics UI with animations and responsive design.
- Secure auth via AWS Cognito.
- Data storage: PostgreSQL for structured data, MongoDB for logs/sensors.
- Cloud: AWS EC2 (hosting), RDS (Postgres), Sagemaker (ML), Lambda (serverless), Cognito (auth).

## Tech Stack
- **Frontend**: Flutter (mobile/web) with WebRTC for video, Twilio for comms, Google Dialogflow for voice.
- **Backend**: Django REST API.
- **Database**: PostgreSQL + MongoDB.
- **ML/DL**: PyTorch models (video analysis, medicine advisor with random forests).
- **Cloud**: AWS (EC2, RDS, Sagemaker, Lambda, Cognito).
- **Voice**: Google Dialogflow.
- **Other**: Docker for local dev, Celery for async tasks.

## Prerequisites
- Python 3.10+ (for backend/ML).
- Flutter SDK (for frontend).
- Docker & Docker Compose (for DBs).
- PostgreSQL client (psql) optional.
- AWS account (for cloud deployment; free tier eligible).
- Google Cloud account for Dialogflow.
- Git.

## Local Setup
1. **Clone/Navigate**:
   ```
   cd c:/Users/dhanush/OneDrive/Desktop/SVAD_CONECT
   git clone <repo> .  # If using git
   ```

2. **Backend**:
   - Create virtual env: `python -m venv backend/venv` (activate: `backend\venv\Scripts\activate` on Windows).
   - Install deps: `pip install -r backend/requirements.txt`.
   - Set env vars: Create `.env` with `SECRET_KEY=your_django_key`, `DB_PASSWORD=pass`, `AWS_ACCESS_KEY=...`, etc.
   - Run migrations: `python backend/manage.py migrate`.
   - Create superuser: `python backend/manage.py createsuperuser`.

3. **Databases**:
   - Start local DBs: `docker-compose up -d` (in root; starts Postgres/Mongo).
   - Update `backend/settings.py` DB URLs if needed (defaults to localhost:5432/postgres, mongodb://localhost:27017/svad).

4. **Frontend**:
   - Install Flutter: Follow https://flutter.dev/docs/get-started/install.
   - Get deps: `cd frontend && flutter pub get`.
   - Set API base URL in `lib/services/api_service.dart` (e.g., http://localhost:8000).

5. **ML Models**:
   - Virtual env: `python -m venv ml_models/venv` (activate).
   - Install: `pip install -r ml_models/requirements.txt`.
   - Run server: `uvicorn ml_models.app:app --reload` (defaults to http://localhost:8001).

6. **Voice Assistant**:
   - Setup Dialogflow agent on Google Cloud.
   - Point webhook to backend URL (e.g., https://yourdomain.com/voice/webhook).

## Running Locally
1. **Databases**: `docker-compose up -d`.
2. **Backend**: `cd backend && python manage.py runserver` (runs on http://localhost:8000).
3. **ML API**: `cd ml_models && uvicorn app:app --reload` (http://localhost:8001).
4. **Frontend**:
   - Web: `cd frontend && flutter run -d chrome`.
   - Mobile: Connect device/emulator, `flutter run`.
5. **Test**:
   - API: Use Postman/curl for endpoints (e.g., POST /api/auth/login).
   - UI: Open browser, interact with booth screen, test video/voice mocks.
   - ML: POST to /predict/medicine with sample data.

## End-to-End Flow (Local Mock)
- User logs in via booth UI.
- Sensor data sent to /api/sensors/.
- Voice query -> Dialogflow -> backend webhook -> ML advice.
- Request consultation -> nearest doctor list -> WebRTC call.

## Deployment
1. **AWS Setup**:
   - Provision EC2 (Ubuntu, install Python/Django).
   - RDS: Create Postgres instance, update connection strings.
   - Sagemaker: Upload/train PyTorch models, get endpoint URL.
   - Lambda: For offline alerts (e.g., trigger nearest doctor).
   - Cognito: User pool for auth, integrate in Django/Flutter.
   - Use `infrastructure/aws-config.yml` as reference (Terraform/CloudFormation placeholders).

2. **Deploy Backend**: SCP to EC2, `gunicorn svad_connect.wsgi` with Nginx/Supervisor.
3. **Deploy Frontend**: `flutter build web`, host on S3 or EC2.
4. **ML**: Deploy to Sagemaker endpoint.
5. **Dialogflow**: Enable webhook to deployed backend URL.
6. **HTTPS/Security**: Use Let's Encrypt, Cognito JWT validation.
7. **CI/CD**: GitHub Actions for tests/deploy (optional).

## Directory Structure
```
svad_connect/
├── frontend/          # Flutter app
├── backend/           # Django project
├── ml_models/         # PyTorch + FastAPI
├── infrastructure/    # Docker, AWS configs
├── docs/              # Additional docs
├── TODO.md            # Progress tracking
├── README.md          # This file
└── .gitignore
```

## Contributing
- Follow PEP8 for Python, Dart style guide for Flutter.
- Update TODO.md as you complete tasks.
- For issues: Open GitHub issues.

## License
MIT License (or specify).

*Note: This is a scaffold; full implementation iterative. Cloud costs apply – monitor AWS billing.*
=======
# SVAD_CONNECT
>>>>>>> 6eecf390c7fce93d68e59e1c4960e27c91426d2b
