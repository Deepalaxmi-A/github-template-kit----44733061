import pandas as pd
import streamlit as st
import logic, llm

st.set_page_config(page_title="Event Registration Insight & Mailer", layout="wide")
st.title("Event Registration Insight & Mailer")

file = st.file_uploader("Upload event_registrations.csv", type="csv")
if not file:
    st.info("Upload a CSV to begin (sample: data/event_registrations.csv).")
    st.stop()
try:
    raw = pd.read_csv(file)
except Exception:
    st.error("Could not read this file as a CSV."); st.stop()
err = logic.validate(raw)
if err:
    st.error(err); st.stop()
df = logic.clean(raw)
st.subheader("Data preview"); st.dataframe(raw.head(20), use_container_width=True)

st.subheader("Attendance dashboard")
c1, c2 = st.columns(2)
by_event, by_dept = logic.metrics(df, "event_name"), logic.metrics(df, "department")
with c1:
    st.write("By event"); st.dataframe(by_event, use_container_width=True)
    st.bar_chart(by_event.set_index("event_name")["attendance_rate_pct"])
with c2:
    st.write("By department"); st.dataframe(by_dept, use_container_width=True)
    st.bar_chart(by_dept.set_index("department")["attendance_rate_pct"])

st.subheader("Emails and report")
event = st.selectbox("Event", sorted(df["event_name"].unique()))
counts = logic.group_counts(df, event)
st.caption(f"{counts['attended']} attended, {counts['absent']} absent (computed with pandas)")
kind = st.radio("Email type", ["thank_you", "missed", "invite"], horizontal=True,
                format_func={"thank_you": "Thank-you (attended)", "missed": "We-missed-you (absent)", "invite": "Invite (new event)"}.get)
new_event = st.text_input("New event name (for invite)") if kind == "invite" else event
dept = st.selectbox("Department", sorted(df["department"].unique()))

if st.button("Draft email"):
    if kind == "thank_you" and counts["attended"] == 0:
        st.warning("This event has zero attendees, so there is nobody to thank."); st.stop()
    if kind == "missed" and counts["absent"] == 0:
        st.warning("Everyone attended, so there is nobody to send a we-missed-you email."); st.stop()
    if kind == "invite" and not new_event.strip():
        st.warning("Enter the new event name."); st.stop()
    try:
        mail = llm.draft_email(kind)
    except llm.LLMError as e:
        st.error(str(e)); st.stop()
    text = mail["subject"] + "\n" + mail["body"]
    gone = logic.missing_placeholders(text, logic.PLACEHOLDERS[1:])  # {event},{department} must appear
    if gone:
        st.warning("AI output is missing placeholders: " + ", ".join(gone) + ". Click Draft again.")
    filled = logic.fill(text, {"name": "Participant", "event": new_event, "department": dept})
    left = logic.unfilled(filled)
    st.write("**Template (with placeholders)**"); st.code(text)
    st.write("**Preview (filled in Python)**"); st.text(filled)
    st.success("Placeholder check passed: none unfilled.") if not left else st.error(f"Unfilled placeholders: {left}")

if st.button("Write HOD report"):
    d = df[(df["event_name"] == event) & (df["department"] == dept)]
    if d.empty:
        st.warning("No registrations for this event and department."); st.stop()
    fb = d["feedback_score"].mean()
    stats = {"event": event, "department": dept, "registrations": int(len(d)),
             "attended": int(d["attended_flag"].sum()),
             "attendance_rate_pct": round(d["attended_flag"].mean() * 100, 1),
             "avg_feedback": None if pd.isna(fb) else round(float(fb), 2)}
    try:
        st.write(llm.hod_report(stats))
    except llm.LLMError as e:
        st.error(str(e))
