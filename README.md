# MediKiosk — Python website prototype

This is a beginner-friendly Python web app built with Streamlit.

## Features
- English, Hindi and Gujarati interface and interview prompts.
- Guided patient interview, one question at a time.
- Answers are placed into an editable review form before saving.
- Optional Gemini follow-up questions when an API key is configured.
- SQLite demo database and a simple doctor dashboard.
- JSON export of demo records.

## Run on Windows
1. Install Python 3.10 or newer.
2. Extract this ZIP file.
3. Open Command Prompt inside the extracted `MediKiosk_Python` folder.
4. Run:
   ```bash
   py -m pip install -r requirements.txt
   py -m streamlit run main.py
   ```
5. Your browser should open the website at `http://localhost:8501`.

If `py` does not work, try `python` instead.

## Optional AI follow-up
The app works without an API key using its built-in guided interview. To enable AI-generated clarification questions:
1. Create a Gemini API key in Google AI Studio.
2. Create a folder named `.streamlit` beside `main.py`.
3. Create `.streamlit/secrets.toml` with:
   ```toml
   GEMINI_API_KEY = "PASTE_YOUR_KEY_HERE"
   ```
4. Restart Streamlit.

Never upload `secrets.toml` or your API key to GitHub. Add `.streamlit/secrets.toml` to `.gitignore`.

## Publish online
This project can be deployed using Streamlit Community Cloud:
1. Push `main.py`, `requirements.txt`, and `README.md` to a GitHub repository.
2. Sign in to Streamlit Community Cloud and connect that repository.
3. Select `main.py` as the app file and deploy.
4. Add `GEMINI_API_KEY` under the app's Secrets settings if using the optional AI feature.

The SQLite database in this demo is local to the app instance and is not a durable production database. For a public multi-user deployment, replace it with a secure hosted database.

## Important limitations
- This prototype is not a certified medical system and is not ready for real patient information.
- It does not diagnose, triage, or recommend treatment.
- The current version is text-first; microphone capture and speech-to-text are not included yet.
- The AI follow-up is optional and may fail if the API key, network, or model service is unavailable.
- Do not use real patient data. Before any real deployment, obtain appropriate clinical, privacy, security, legal and regulatory review; add authentication, access controls, encryption, consent management, audit logs, backups and secure hosting.
- ABHA/ABDM is not connected. Do not represent a simulated feature as an official integration.
