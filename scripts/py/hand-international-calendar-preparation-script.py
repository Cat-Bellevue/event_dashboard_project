# %%
from icalendar import Calendar
from datetime import date
import pandas as pd


# --- Config ---
ICAL_FILE = (
    r'C:\Users\aly\Documents\PROJET_PRO\TRAINING\2-DATA_PROJECTS\event_dashboard_project\static_data\handball-international-calendar-2025-2026.ics')

# --- Open and parse calendar ---
with open(ICAL_FILE, "r") as f:
    cal = Calendar.from_ical(f.read())

#print(f"📅 Calendar contains {len(cal.walk('VEVENT'))} events")
rows = []
# --- Iterate over events ---
for event in cal.walk():
    if event.name == "VEVENT" :
        rows.append({
        "match":       str(event.get("SUMMARY", "No title")),
        "start":       event.get("DTSTART").dt,
        "end":         event.get("DTEND").dt,

        "description": str(event.get("DESCRIPTION", "")),
        "uid":         str(event.get("UID", "")),
    })

df = pd.DataFrame(rows)
#print(df.head())

# %%
# Reorder columns
#df = df.sort_values("start")
#print(df.head())

# %%
# Save to CSV
df.to_csv(r'C:\Users\aly\Documents\PROJET_PRO\TRAINING\2-DATA_PROJECTS\event_dashboard_project\output\calendar_euro_hand_events.csv', index=False)
print("✅ Saved to calendar_euro_hand_events.csv")
