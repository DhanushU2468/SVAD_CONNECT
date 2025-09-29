 on frontend
 # SVAD Connect Project TODO

## 1. Project Structure Setup
- [x] Create root directories: frontend/, backend/, ml_models/, infrastructure/, docs/
- [x] Create .gitignore with standard entries for Python/Flutter/Docker
- [x] Create README.md with project overview, setup instructions, and run commands
- [ ] Initialize git repository (optional: user can do `git init`)

## 2. Backend (Django REST API)
- [x] Create backend/requirements.txt with Django, DRF, psycopg2, pymongo, etc.
- [x] Run `django-admin startproject svad_connect backend/` and adjust structure
- [x] Create Django apps: users, consultations, sensors, ml_integration, voice
- [x] Define models (e.g., User, Doctor, Consultation, SensorData) in respective apps
- [x] Create serializers and views for core endpoints (auth, consultations, sensor ingest, ML calls)
- [x] Configure settings.py for CORS, DB connections (Postgres/Mongo), AWS env vars
- [x] Add URL routing and initial migrations

## 3. Database Setup
- [x] Create infrastructure/docker-compose.yml for local Postgres and MongoDB
- [x] Define Django DB routers if needed for Postgres/Mongo split
- [x] Run migrations to set up schemas

## 4. Frontend (Flutter)
- [x] Initialize Flutter project: `flutter create frontend/`
- [x] Update pubspec.yaml with dependencies: flutter_webrtc, twilio_flutter, dialog_flowtter, http, flutter_bloc, animations
- [x] Create lib/ structure: screens/ (booth_ui, consultation, voice_chat), services/ (api, webrtc, dialogflow), models/
- [x] Implement high-graphics booth UI: Animated widgets, asset images/videos for medical theme
- [x] Add screens for auth, sensor display, video call, voice input, ML advice display
- [x] Integrate API calls to backend

## 5. ML/DL (PyTorch) - Skipped for now
- [ ] Create ml_models/requirements.txt: torch, torchvision, fastapi, uvicorn
- [ ] Implement video_analyzer.py: Simple PyTorch CNN for SVM-like video classification (placeholder)
- [ ] Implement medicine_advisor.py: PyTorch model with random forest integration for advice
- [ ] Create FastAPI app.py to serve models via endpoints
- [ ] Add integration in backend to call ML API

## 6. Integrations
- [ ] Voice: Create backend/voice/webhook.py for Dialogflow fulfillment (e.g., intent handling for queries)
- [ ] WebRTC/Twilio: Configure in Flutter for video/SMS; backend signaling server if needed
- [ ] Cloud: Create infrastructure/aws-config.yml with placeholders for EC2, RDS, Sagemaker, Lambda, Cognito
- [ ] IoT: Add Django endpoint for sensor data ingestion (e.g., POST /sensors/)

## 7. Testing and Local Run
- [ ] Backend: Run `python backend/manage.py runserver` and test endpoints (e.g., via curl/Postman)
- [ ] Frontend: Run `flutter run` and verify high-graphics UI
- [ ] DB: Start Docker compose and confirm connections
- [ ] ML: Run `uvicorn ml_models.app:app` and test inference
- [ ] End-to-end: Mock flow (user login -> consultation -> voice query -> ML advice)
- [ ] Use browser_action to verify Flutter web UI graphics

## 8. Deployment Instructions
- [ ] Document AWS setup: Provision EC2/RDS/Sagemaker/Lambda/Cognito
- [ ] Dialogflow: Setup agent and integrate webhook URL
- [ ] Deploy backend to EC2, ML to Sagemaker, frontend to web (Flutter build web)
- [ ] Security: Enable HTTPS, Cognito auth flows

*Update this file as steps are completed. Next: Proceed to structure setup.*
