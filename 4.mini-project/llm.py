"""Groq calls only. Prompts are read from prompts/. No contact details are ever sent."""
import json, os, re
from pathlib import Path
from dotenv import load_dotenv
load_dotenv()
MODEL = "llama-3.3-70b-versatile"

class LLMError(Exception):
    pass

def _key():
    key = os.getenv("GROQ_API_KEY")
    if not key:
        try:
            import streamlit as st
            key = st.secrets.get("GROQ_API_KEY")
        except Exception:
            key = None
    if not key:
        raise LLMError("GROQ_API_KEY not found. Add it to .env or Streamlit secrets.")
    return key

def _ask(prompt):
    try:
        from groq import Groq
        r = Groq(api_key=_key()).chat.completions.create(
            model=MODEL, temperature=0.4, messages=[{"role": "user", "content": prompt}])
        text = (r.choices[0].message.content or "").strip()
    except LLMError:
        raise
    except Exception as e:
        raise LLMError(f"Groq API error: {e}")
    if not text:
        raise LLMError("The AI returned an empty response. Please try again.")
    return text

def _prompt(name):
    return (Path(__file__).parent / "prompts" / name).read_text(encoding="utf-8")

def draft_email(kind):
    """kind: thank_you | missed | invite. Returns {'subject','body'} containing placeholders."""
    raw = _ask(_prompt(f"email_{kind}.txt"))
    raw = re.sub(r"^```(?:json)?|```$", "", raw.strip(), flags=re.M).strip()
    try:
        data = json.loads(raw)
        assert data["subject"].strip() and data["body"].strip()
    except Exception:
        raise LLMError("The AI returned invalid output (expected JSON with subject and body). Please retry.")
    return data

def hod_report(stats):
    """stats: dict computed by pandas (event name, department, numbers)."""
    return _ask(_prompt("hod_report.txt").replace("{stats}", json.dumps(stats, indent=2)))
