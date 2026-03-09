# %% [markdown]
# ### Gymnastic calendar  - Suisse
# Phase 1 - Basic webscraping
# Aim : Understand how to scrape this info. 
# %%
import pandas as pd
import requests
import re
from bs4 import BeautifulSoup

# %%
url = "https://www.stv-fsg.ch/fr/calendrier/#dateStart=2026-03-02&dateStop=2027-03-07&eventType=%C3%89v%C3%A9nements+sportifs"
navigator = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64)'

# Collect the first page of Chuck Norris facts
html_page = requests.get(url, headers={'User-Agent': navigator})

# %%
# Create a BeautifulSoup object ie parse HTML content
soup = BeautifulSoup(html_page.text, 'html.parser')

# %%
list_items = soup.find(class_="c-event-result-list__items")

# %%
calendar = []
for item in list_items.find_all("div"):
    try:
        date = item.find("div", class_="c-event-result__team").get_text(strip=True)
        #print(date)
    except AttributeError:
        pass
    try:
        event = item.find("div", class_="c-event-result__event").get_text(strip=True)
        #print(event)
    except AttributeError:
        pass
    try:
        link = item.find("div", class_="c-event-result__button").find("a")["href"]
        #print(link)
    except AttributeError:
        pass  
    calendar.append({"date": date, "event": event, "link": link})    

# %%
# Converting the output into a DataFrame
df_calendar = pd.DataFrame(calendar)
pd.set_option('display.max_colwidth', 1000)
#df_calendar.head()

# %%
# Split the 'date' column into 'start', 'end', and 'location'
df_calendar[['start', 'temp']] = df_calendar['date'].str.split('\n                                    \n                                        -', n=1, expand=True)
df_calendar['end'] = df_calendar["temp"].str[0:11]
df_calendar['location'] = df_calendar["temp"].str[-10:]

# %%
# Other option to extract start date
#df_calendar["start"] = df_calendar["date"].apply(lambda x: re.search(r'^(\d{2}\.\d{2}\.\d{4})', x).group(0))

# %%
df_calendar = df_calendar[['start', 'end', 'event', 'location', 'link']]
df_calendar.drop_duplicates(inplace=True)
#df_calendar.head()
# %%
df_calendar.to_csv(r"C:\Users\aly\Documents\PROJET_PRO\TRAINING\2-DATA_PROJECTS\event_dashboard_project\output\gym_suisse_calendar.csv", index=False)


