# MediKiosk — Original Design + Python Backend

This version keeps the team's original HTML/CSS/JavaScript interface and connects patient records to a Python Flask + SQLite backend.

## Run locally
1. Install Python 3.10+.
2. In this folder run `py -m pip install -r requirements.txt`.
3. Run `py app.py`.
4. Open http://127.0.0.1:8501.

## Deploy
This is a Flask app, not a Streamlit app. Deploy it to a Python web host that supports Flask/Gunicorn. Use `app:app` as the WSGI entry point or the included Procfile. If changing hosts, set the start command to `gunicorn app:app`.

## What this version does
- Preserves the original MediKiosk clinic interface and patient workflow.
- Uses a central SQLite database through Python API endpoints instead of browser-only IndexedDB/localStorage.
- Keeps browser speech recognition for English and Hindi where the browser supports those languages.
- Keeps the original client-side form and doctor dashboard behaviour.

## Important
This is a hackathon/demo prototype, not a production medical records system. Use fictional data only. Before handling real patient information, add authentication, role-based permissions, encryption, secure managed database, backups, audit logging, consent and appropriate clinical/privacy/legal review. Browser speech recognition availability and quality vary by browser/device. The current version does not provide an AI diagnosis or treatment recommendations.
