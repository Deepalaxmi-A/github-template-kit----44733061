"""All counts, averages and placeholder handling live here (pandas/Python, never the LLM)."""
import re
import pandas as pd

REQUIRED = ["reg_id","event_name","department","year_of_study","registered_on","attended","feedback_score"]
PLACEHOLDERS = ["{name}", "{event}", "{department}"]

def validate(df):
    """Return an error message, or None if the file is fine."""
    if df is None or df.empty:
        return "The file is empty."
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        return "Missing required columns: " + ", ".join(missing)
    return None

def clean(df):
    df = df.copy()
    df["attended"] = df["attended"].astype(str).str.strip().str.title()
    df["attended_flag"] = (df["attended"] == "Yes").astype(int)
    df["feedback_score"] = pd.to_numeric(df["feedback_score"], errors="coerce")
    return df

def metrics(df, by):
    g = df.groupby(by).agg(registrations=("reg_id", "count"),
                           attended=("attended_flag", "sum"),
                           avg_feedback=("feedback_score", "mean")).reset_index()
    g["attendance_rate_pct"] = (g["attended"] / g["registrations"] * 100).round(1)
    g["avg_feedback"] = g["avg_feedback"].round(2)
    return g

def group_counts(df, event):
    d = df[df["event_name"] == event]
    return {"attended": int(d["attended_flag"].sum()), "absent": int((d["attended_flag"] == 0).sum())}

def unfilled(text):
    return re.findall(r"\{[^{}]*\}", text)

def missing_placeholders(text, needed):
    return [p for p in needed if p not in text]

def fill(text, values):
    for k, v in values.items():
        text = text.replace("{" + k + "}", str(v))
    return text
