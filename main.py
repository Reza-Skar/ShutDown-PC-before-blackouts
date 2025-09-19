import requests
from time import sleep
import datetime , os
from playsound import playsound
import jdatetime

BASE_URL = "https://uiapi2.saapa.ir/api/ebills"
AUTH_TOKEN = "Tokene Shoma" # Baraye daryafte token README.md ra motale namayid 
BILL_IDENTIFIER = "Shenase Ghabze Khane"
MP3_Path = "alarm.mp3"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:138.0) Gecko/20100101 Firefox/138.0",
    "Accept": "application/json, text/plain, */*",
    "Accept-Language": "en-US,en;q=0.5",
    "Content-Type": "application/json; charset=utf-8",
    "Referer": "https://bargheman.com/",
    "Origin": "https://bargheman.com",
    "Sec-GPC": "1",
    "Sec-Fetch-Dest": "empty",
    "Sec-Fetch-Mode": "cors",
    "Sec-Fetch-Site": "cross-site",
    "Authorization": AUTH_TOKEN,
    "Connection": "keep-alive"
}

def get_planned_blackouts():
    url = f"{BASE_URL}/PlannedBlackoutsReport"
    today = jdatetime.date.today().strftime("%Y/%m/%d")
    data = {
        "bill_id": BILL_IDENTIFIER,
        "from_date": today,
        "to_date": today
    }

    response = requests.post(
        url=url,
        headers=headers,
        json=data,
        timeout=30
    )
    
    response.raise_for_status()
    return response.json()["data"][0]["outage_time"]

        
print("Getting data from Barghe Man ...")

offtime = get_planned_blackouts()
alarm = False

while True:
    time = (datetime.datetime.now().replace(hour=int(offtime.split(":")[0]),minute=int(offtime.split(":")[1])) - datetime.datetime.now()).total_seconds()
    if (time <= 0):
        break
    else:
        if ((time <= (15 * 60)) and (not alarm)):
            alarm = True
            playsound(MP3_Path)
        if (time <= (4 * 60)):
            os.system("shutdown /s /t 1")
            break
    sleep(2)