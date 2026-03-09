# %% [markdown]
# ### Gymnastic calendar  

# %% [markdown]
# Site to scrap
# https://thegymter.net/2026-gymnastics-calendar/

# %%
import pandas as pd
import requests
import re
from bs4 import BeautifulSoup

# %%
url = "https://thegymter.net/2026-gymnastics-calendar/"
navigator = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'

# Collect the first page of Chuck Norris facts
html_page = requests.get(url, headers={'User-Agent': navigator})

#print(f"Status Code: {html_page.status_code}")

# %%
# Create a BeautifulSoup object ie parse HTML content
soup = BeautifulSoup(html_page.text, 'html.parser')

# %%
# Find the table inside .entry-content
entry_content = soup.find(class_="entry-content")
table = entry_content.find("table")
rows = table.find("tbody").find_all("tr")

# Extract data
calendar = []
for row in rows:
    cells = row.find_all("td")
    if len(cells) == 3:
        date = cells[0].get_text(strip=True)
        meet_tag = cells[1].find("a")
        meet = meet_tag.get_text(strip=True) if meet_tag else cells[1].get_text(strip=True)
        link = meet_tag["href"] if meet_tag else None
        location = cells[2].get_text(strip=True)
        calendar.append({"date": date, "meet": meet, "location": location, "link": link})

# %%
# Trying to convert into a DataFrame
df_calendar = pd.DataFrame(calendar).iloc[1:]  # Skip the header row
#df_calendar.head()

# %%# Save to CSV
df_calendar.to_csv(r'C:\Users\aly\Documents\PROJET_PRO\TRAINING\2-DATA_PROJECTS\event_dashboard_project\output\calendar_gym_events.csv', index=False)
print("✅ Saved to calendar_gym_events.csv")



