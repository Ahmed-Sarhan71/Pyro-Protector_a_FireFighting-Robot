import urllib.request
import urllib.parse

CHANNEL_ID = "YOUR_CHANNEL_ID"
WRITE_KEY = "YOUR_WRITE_KEY"
BASE_URL = "https://api.thingspeak.com/update"


def send(temp, humidity, flame, water_level):
    params = urllib.parse.urlencode({
        "api_key": WRITE_KEY,
        "field1": temp if temp is not None else "",
        "field2": humidity if humidity is not None else "",
        "field3": 1 if flame else 0,
        "field4": water_level if water_level >= 0 else "",
    })
    url = f"{BASE_URL}?{params}"
    try:
        urllib.request.urlopen(url, timeout=5)
    except Exception as e:
        print(f"ThingSpeak send error: {e}")
