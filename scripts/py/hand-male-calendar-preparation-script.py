# %%
import requests
from icalendar import Calendar
from datetime import datetime
import pandas as pd


# --- Config ---
ICAL_URL = (
    "https://calendar.google.com/calendar/ical/6g97pp2kp3h6cjtimgfl2q0rsv1bhi73%40import.calendar.google.com/public/basic.ics")


# --- Fetch and parse calendar ---
response = requests.get(ICAL_URL)
cal = Calendar.from_ical(response.text)

# Need to add a row to filter only events starting after today's date


rows = []
# --- Iterate over events ---
for event in cal.walk():
     if event.name == "VEVENT":      
        rows.append({
        "title":       str(event.get("SUMMARY", "No title")),
        "start":       event.get("DTSTART").dt,
        "end":         event.get("DTEND").dt,
        "location":    str(event.get("LOCATION", "")),
        "description": str(event.get("DESCRIPTION", "")),
        "uid":         str(event.get("UID", "")),
    })

df = pd.DataFrame(rows).sort_values("start")


# %%
# Split column "title" into two new columns
df[["week", "match"]] = df["title"].str.split("//", expand=True)
df["week"] = df["week"].str.strip("LSL -" )
df[["salle", "town"]] = df["location"].str.split(" - ", expand=True)

# %%
# Reorder columns
df = df[["week", "match", "start", "end", "location", "description", "uid"]]

# %%
# Save to CSV
df.to_csv(r'C:\Users\aly\Documents\PROJET_PRO\TRAINING\2-DATA_PROJECTS\event_dashboard_project\output\calendar_hand_events.csv', index=False)
print("✅ Saved to calendar_hand_events.csv")

df.head()