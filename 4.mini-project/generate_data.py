"""Creates synthetic data/event_registrations.csv (no real personal data)."""
import random, pandas as pd
from datetime import date, timedelta
random.seed(42)
events = ["AI Workshop", "Web Dev Bootcamp", "Data Science Talk", "Cyber Security Seminar", "Cloud Computing Bootcamp"]
depts = ["CSE", "ECE", "IT", "EEE", "Civil"]
rows = []
for i in range(1, 150):
    ev = random.choice(events)
    dept = random.choice(depts)
    att = "No" if ev == "Cloud Computing Bootcamp" else random.choices(["Yes", "No"], [0.7, 0.3])[0]  # zero-attendee event
    fb = random.randint(1, 5) if att == "Yes" and random.random() < 0.9 else ""
    rows.append([f"R{i:03d}", ev, dept, random.randint(1, 4), date(2026, 9, 1) + timedelta(days=random.randint(0, 40)), att, fb])
rows.append(["R150", "AI Workshop", "Mechanical", 3, date(2026, 9, 20), "Yes", 4])  # department with one registration
pd.DataFrame(rows, columns=["reg_id","event_name","department","year_of_study","registered_on","attended","feedback_score"]).to_csv("data/event_registrations.csv", index=False)
print("Created data/event_registrations.csv with", len(rows), "rows")
