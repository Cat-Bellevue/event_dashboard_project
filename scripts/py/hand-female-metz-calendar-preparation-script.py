# %%
import requests
from icalendar import Calendar
from datetime import date, datetime, timezone
import pandas as pd


# --- Config ---
ICAL_URL = (
    "https://competition-calendar.ffhandball.fr/c-28717/s-2662.ics")
# Metz Coupe de France calendar

# --- Fetch and parse calendar ---
response = requests.get(ICAL_URL)
cal = Calendar.from_ical(response.text)

# Need to add a row to filter only events starting after today's date
# Start date

rows = []
# --- Iterate over events ---
for event in cal.walk():
    if event.name == "VEVENT" :
  #      if (event.get("DTSTART").dt >= datetime.now(timezone.utc)):  
            rows.append({
            "match":       str(event.get("SUMMARY", "No title")),
            "start":       event.get("DTSTART").dt,
            "end":         event.get("DTEND").dt,
            "location":    str(event.get("LOCATION", "")),
            "description": str(event.get("DESCRIPTION", "")),
            "uid":         str(event.get("UID", "")),
        })

df = pd.DataFrame(rows)
#print(df.head())

# %%
# Split column "title" into two new columns
df["type"] = 'Coupe de France'
df["town"] = df["location"].str.lstrip(", ")

#print(df.head())
# %%
# Reorder columns
df = df[["type", "match", "start", "end", "location", "town","description", "uid"]].sort_values("start")
print(df.head())

# %%
# Save to CSV
df.to_csv(r'C:\Users\aly\Documents\PROJET_PRO\TRAINING\2-DATA_PROJECTS\event_dashboard_project\output\calendar_metzhand_events.csv', index=False)
print("✅ Saved to calendar_metz_hand_events.csv")
