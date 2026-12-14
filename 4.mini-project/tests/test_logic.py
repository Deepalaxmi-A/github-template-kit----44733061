import sys, pathlib; sys.path.insert(0, str(pathlib.Path(__file__).parent.parent))
import pandas as pd, logic
df = logic.clean(pd.read_csv("data/event_registrations.csv"))
ev = logic.metrics(df, "event_name").set_index("event_name")
dp = logic.metrics(df, "department").set_index("department")
checks = {
 "T1 valid file passes": logic.validate(pd.read_csv("data/event_registrations.csv")) is None,
 "T2 empty file rejected": logic.validate(pd.DataFrame()) is not None,
 "T3 wrong columns rejected": logic.validate(pd.DataFrame({"a": [1]})) is not None,
 "T4 at least 120 rows": len(df) >= 120,
 "T5 zero-attendee event = 0%": ev.loc["Cloud Computing Bootcamp", "attendance_rate_pct"] == 0,
 "T6 one-registration dept": dp.loc["Mechanical", "registrations"] == 1,
 "T7 rate matches manual calc": ev.loc["AI Workshop", "attendance_rate_pct"] == round(df[df.event_name=="AI Workshop"].attended_flag.mean()*100, 1),
 "T8 placeholders filled": logic.unfilled(logic.fill("Hi {name}, {event} {department}", {"name":"A","event":"B","department":"C"})) == [],
 "T9 unfilled detected": logic.unfilled("Hi {name}") == ["{name}"],
 "T10 missing placeholder detected": logic.missing_placeholders("Hi {name}", logic.PLACEHOLDERS) == ["{event}", "{department}"],
}
for k, v in checks.items(): print("PASS" if v else "FAIL", k)
sys.exit(0 if all(checks.values()) else 1)
