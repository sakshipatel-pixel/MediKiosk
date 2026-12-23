import os
import json
import sqlite3
from datetime import datetime
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).parent
DB_PATH = APP_DIR / "medikiosk.db"

LANGUAGES = {
    "English": {
        "title": "MediKiosk",
        "subtitle": "A simple, multilingual patient registration assistant",
        "choose_language": "Choose your language",
        "start": "Start patient interview",
        "name": "Patient full name",
        "age": "Age",
        "phone": "Phone number",
        "problem": "What problem are you experiencing today?",
        "duration": "How long have you had this problem?",
        "medicines": "Are you currently taking any medicines? If none, type 'None'.",
        "allergies": "Do you have any known allergies? If none, type 'None'.",
        "history": "Any important past medical history? If none, type 'None'.",
        "submit": "Save registration",
        "saved": "Registration saved successfully.",
        "unknown": "I don't know",
        "patient_form": "Patient registration",
        "doctor": "Doctor dashboard",
        "summary": "Patient summary",
        "confirm": "Please review your answers. Correct anything that is not accurate before saving.",
        "consent": "I consent to sharing these answers with the healthcare professional for this visit.",
        "not_diagnosis": "This assistant collects information only. It does not diagnose conditions or recommend treatment.",
        "records": "Saved registrations",
        "no_records": "No registrations have been saved yet.",
        "ai_note": "AI assistant: ",
        "ask": "Ask assistant",
        "answer": "Your answer",
        "next": "Next question",
        "edit": "Edit answers below before saving.",
        "privacy": "Demo notice: use fictional patient information only. Do not enter real patient data in this demo.",
        "delete": "Delete all demo records",
        "deleted": "Demo records deleted."
    },
    "Hindi": {
        "title": "MediKiosk",
        "subtitle": "मरीज पंजीकरण के लिए सरल बहुभाषी सहायक",
        "choose_language": "अपनी भाषा चुनें",
        "start": "मरीज का इंटरव्यू शुरू करें",
        "name": "मरीज का पूरा नाम",
        "age": "उम्र",
        "phone": "फोन नंबर",
        "problem": "आज आपको क्या परेशानी हो रही है?",
        "duration": "यह परेशानी कब से है?",
        "medicines": "क्या आप अभी कोई दवा ले रहे हैं? नहीं तो 'नहीं' लिखें।",
        "allergies": "क्या आपको किसी चीज़ से एलर्जी है? नहीं तो 'नहीं' लिखें।",
        "history": "क्या पहले कोई महत्वपूर्ण बीमारी रही है? नहीं तो 'नहीं' लिखें।",
        "submit": "पंजीकरण सेव करें",
        "saved": "पंजीकरण सफलतापूर्वक सेव हो गया।",
        "unknown": "मुझे नहीं पता",
        "patient_form": "मरीज पंजीकरण",
        "doctor": "डॉक्टर डैशबोर्ड",
        "summary": "मरीज का सारांश",
        "confirm": "सेव करने से पहले अपने जवाब जांचें और गलत जानकारी सुधारें।",
        "consent": "मैं इस विज़िट के लिए अपने जवाब स्वास्थ्यकर्मी के साथ साझा करने की सहमति देता/देती हूं।",
        "not_diagnosis": "यह सहायक केवल जानकारी एकत्र करता है। यह बीमारी का निदान या इलाज की सलाह नहीं देता।",
        "records": "सेव किए गए पंजीकरण",
        "no_records": "अभी तक कोई पंजीकरण सेव नहीं हुआ है।",
        "ai_note": "AI सहायक: ",
        "ask": "सहायक से पूछें",
        "answer": "आपका जवाब",
        "next": "अगला सवाल",
        "edit": "सेव करने से पहले नीचे जवाब बदल सकते हैं।",
        "privacy": "डेमो सूचना: केवल काल्पनिक मरीज की जानकारी इस्तेमाल करें। इस डेमो में असली मरीज की जानकारी न डालें।",
        "delete": "सभी डेमो रिकॉर्ड हटाएं",
        "deleted": "डेमो रिकॉर्ड हटा दिए गए।"
    },
    "Gujarati": {
        "title": "MediKiosk",
        "subtitle": "દર્દીની નોંધણી માટે સરળ બહુભાષી સહાયક",
        "choose_language": "તમારી ભાષા પસંદ કરો",
        "start": "દર્દીનો ઇન્ટરવ્યૂ શરૂ કરો",
        "name": "દર્દીનું પૂરું નામ",
        "age": "ઉંમર",
        "phone": "ફોન નંબર",
        "problem": "આજે તમને શું તકલીફ થઈ રહી છે?",
        "duration": "આ તકલીફ કેટલા સમયથી છે?",
        "medicines": "શું તમે હાલમાં કોઈ દવા લો છો? ન હોય તો 'નથી' લખો.",
        "allergies": "શું તમને કોઈ વસ્તુથી એલર્જી છે? ન હોય તો 'નથી' લખો.",
        "history": "અગાઉ કોઈ મહત્વની બીમારી રહી છે? ન હોય તો 'નથી' લખો.",
        "submit": "નોંધણી સાચવો",
        "saved": "નોંધણી સફળતાપૂર્વક સાચવાઈ.",
        "unknown": "મને ખબર નથી",
        "patient_form": "દર્દીની નોંધણી",
        "doctor": "ડૉક્ટર ડેશબોર્ડ",
        "summary": "દર્દીનો સારાંશ",
        "confirm": "સાચવતા પહેલાં જવાબો તપાસો અને ખોટી માહિતી સુધારો.",
        "consent": "આ મુલાકાત માટે મારા જવાબો આરોગ્ય કર્મચારી સાથે શેર કરવાની હું સંમતિ આપું છું.",
        "not_diagnosis": "આ સહાયક માત્ર માહિતી એકત્ર કરે છે. તે રોગનું નિદાન કે સારવારની સલાહ આપતું નથી.",
        "records": "સાચવેલી નોંધણીઓ",
        "no_records": "હજુ સુધી કોઈ નોંધણી સાચવાઈ નથી.",
        "ai_note": "AI સહાયક: ",
        "ask": "સહાયકને પૂછો",
        "answer": "તમારો જવાબ",
        "next": "આગળનો પ્રશ્ન",
        "edit": "સાચવતા પહેલાં નીચેના જવાબો બદલી શકો છો.",
        "privacy": "ડેમો સૂચના: માત્ર કાલ્પનિક દર્દીની માહિતી વાપરો. આ ડેમોમાં વાસ્તવિક દર્દીની માહિતી દાખલ ન કરો.",
        "delete": "બધા ડેમો રેકોર્ડ કાઢી નાખો",
        "deleted": "ડેમો રેકોર્ડ કાઢી નાખ્યા."
    }
}

FIELDS = ["name", "age", "phone", "problem", "duration", "medicines", "allergies", "history"]

def tr(key):
    return LANGUAGES[st.session_state.language][key]

def db_connect():
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS patients (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            created_at TEXT NOT NULL,
            language TEXT NOT NULL,
            name TEXT,
            age TEXT,
            phone TEXT,
            problem TEXT,
            duration TEXT,
            medicines TEXT,
            allergies TEXT,
            history TEXT
        )
    """)
    return conn

def ai_followup(question, answer, language):
    """Optional Gemini follow-up. Falls back safely if no API key is configured."""
    api_key = st.secrets.get("GEMINI_API_KEY", os.getenv("GEMINI_API_KEY", ""))
    if not api_key:
        return None
    try:
        from google import genai
        client = genai.Client(api_key=api_key)
        prompt = (
            f"You are a careful patient-registration assistant. Language: {language}. "
            "Do not diagnose, recommend treatment, or invent facts. "
            "If the answer is unclear, ask one short clarification question in the same language. "
            "If it is clear, reply with a short acknowledgement. "
            f"Question: {question}\nPatient answer: {answer}"
        )
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=prompt
        )
        return response.text.strip() if response and response.text else None
    except Exception:
        return None

def save_patient(data):
    conn = db_connect()
    conn.execute(
        """INSERT INTO patients
        (created_at, language, name, age, phone, problem, duration, medicines, allergies, history)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)""",
        [datetime.now().isoformat(timespec="seconds"), st.session_state.language] +
        [data.get(field, "") for field in FIELDS]
    )
    conn.commit()
    conn.close()

def load_patients():
    conn = db_connect()
    conn.row_factory = sqlite3.Row
    rows = conn.execute("SELECT * FROM patients ORDER BY id DESC").fetchall()
    conn.close()
    return [dict(row) for row in rows]

st.set_page_config(page_title="MediKiosk", page_icon="🏥", layout="wide")
st.markdown("""
<style>
.main {background:#f7f9fc;}
.block-container {padding-top:2rem; max-width:1100px;}
.hero {padding:1.4rem 1.6rem; border-radius:18px; background:linear-gradient(120deg,#e8f3ff,#f0fbf7); border:1px solid #dce9f4;}
.small-note {color:#536273; font-size:0.9rem;}
.stButton>button {border-radius:10px; min-height:2.6rem;}
</style>
""", unsafe_allow_html=True)

if "language" not in st.session_state:
    st.session_state.language = "English"
if "answers" not in st.session_state:
    st.session_state.answers = {f: "" for f in FIELDS}
if "step" not in st.session_state:
    st.session_state.step = 0
if "interview_started" not in st.session_state:
    st.session_state.interview_started = False

with st.sidebar:
    st.title("🏥 MediKiosk")
    st.session_state.language = st.selectbox(
        "Language / भाषा / ભાષા",
        ["English", "Hindi", "Gujarati"],
        index=["English", "Hindi", "Gujarati"].index(st.session_state.language)
    )
    page = st.radio("Open page", ["Patient registration", "Doctor dashboard"],
                    format_func=lambda x: tr("patient_form") if x == "Patient registration" else tr("doctor"))
    st.divider()
    st.caption(tr("privacy"))
    st.caption(tr("not_diagnosis"))

st.markdown(f"""
<div class="hero">
<h1>🏥 {tr('title')}</h1>
<p>{tr('subtitle')}</p>
</div>
""", unsafe_allow_html=True)
st.write("")

if page == "Patient registration":
    st.subheader(tr("patient_form"))
    st.info(tr("privacy"))
    st.caption(tr("not_diagnosis"))

    if not st.session_state.interview_started:
        st.write("**" + tr("choose_language") + "**")
        st.write("Select English, Hindi or Gujarati from the left sidebar.")
        if st.button(tr("start"), type="primary"):
            st.session_state.interview_started = True
            st.session_state.step = 0
            st.rerun()
    else:
        step = st.session_state.step
        if step < len(FIELDS):
            field = FIELDS[step]
            prompt = tr(field)
            st.progress((step + 1) / len(FIELDS))
            st.markdown(f"### {tr('ai_note')}{prompt}")
            if field == "age":
                answer = st.text_input(tr("answer"), value=st.session_state.answers[field], key=f"ans_{field}")
            else:
                answer = st.text_area(tr("answer"), value=st.session_state.answers[field],
                                      key=f"ans_{field}", height=90)
            col1, col2 = st.columns(2)
            with col1:
                if st.button(tr("unknown"), key="unknown_btn"):
                    st.session_state.answers[field] = tr("unknown")
                    st.session_state.step += 1
                    st.rerun()
            with col2:
                if st.button(tr("next"), type="primary", key="next_btn"):
                    st.session_state.answers[field] = answer.strip()
                    followup = ai_followup(prompt, answer.strip(), st.session_state.language) if answer.strip() else None
                    if followup:
                        st.info(f"{tr('ai_note')}{followup}")
                    st.session_state.step += 1
                    st.rerun()
        else:
            st.success(tr("confirm"))
            st.write(tr("edit"))
            with st.form("review_form"):
                edited = {}
                labels = [tr(f) for f in FIELDS]
                for field, label in zip(FIELDS, labels):
                    edited[field] = st.text_input(label, value=st.session_state.answers.get(field, ""))
                consent = st.checkbox(tr("consent"))
                submitted = st.form_submit_button(tr("submit"), type="primary")
                if submitted:
                    if not consent:
                        st.error("Please provide consent before saving.")
                    elif not edited["name"].strip() or not edited["problem"].strip():
                        st.error("Please enter at least the patient name and today's concern.")
                    else:
                        save_patient(edited)
                        st.success(tr("saved"))
                        st.session_state.answers = {f: "" for f in FIELDS}
                        st.session_state.step = 0
                        st.session_state.interview_started = False
                        st.rerun()
            if st.button("Restart interview"):
                st.session_state.answers = {f: "" for f in FIELDS}
                st.session_state.step = 0
                st.session_state.interview_started = False
                st.rerun()

else:
    st.subheader(tr("doctor"))
    records = load_patients()
    if not records:
        st.info(tr("no_records"))
    else:
        st.metric(tr("records"), len(records))
        for record in records:
            with st.expander(f"#{record['id']} · {record.get('name') or 'Unnamed'} · {record['created_at']}"):
                st.write(f"**Language:** {record['language']}")
                for field in FIELDS:
                    st.write(f"**{field.title()}:** {record.get(field) or '—'}")
                st.caption("Patient-reported information; verify with the patient.")
        st.download_button(
            "Download records as JSON",
            data=json.dumps(records, ensure_ascii=False, indent=2),
            file_name="medikiosk_demo_records.json",
            mime="application/json"
        )
    st.warning("Demo dashboard only. Add authentication, role-based access, encryption, audit logs and a secure database before any real-world use.")
    if st.button(tr("delete"), type="secondary"):
        conn = db_connect()
        conn.execute("DELETE FROM patients")
        conn.commit()
        conn.close()
        st.success(tr("deleted"))
        st.rerun()

st.divider()
st.caption("MediKiosk prototype • Python + Streamlit + SQLite • For demonstration and learning only")
