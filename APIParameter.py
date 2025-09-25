Latitude = 40.767570
Longitude = -111.844414
Latitude_Jammu = 32.726601
Longitude_Jammu = 74.857025

parameters= {
    "lat" : Latitude_Jammu,
    "lng" : Longitude_Jammu,
}
URL = "https://api.sunrise-sunset.org/json"

import requests
import json
from datetime import datetime, timedelta, timezone

from datetime import datetime, timedelta, timezone

from datetime import datetime, timedelta, timezone


def fromUTCtoIST(utc_str):
    # Parse string like "12:49:31 AM" (UTC)
    utc_time = datetime.strptime(utc_str, "%I:%M:%S %p")

    # Attach UTC timezone
    utc_time = utc_time.replace(tzinfo=timezone.utc)

    # Define IST offset (UTC + 5:30)
    ist_offset = timedelta(hours=5, minutes=30)
    ist_time = utc_time.astimezone(timezone(ist_offset))

    # Return 24-hour formatted IST time
    return ist_time.strftime("%H:%M:%S")


response = requests.get(url = URL, params= parameters)
response.raise_for_status()
data = response.json()
print(json.dumps(data, indent=4))

sunrise= data["results"]["sunrise"]
sunset= data["results"]["sunset"]

sunrise_ist= fromUTCtoIST(sunrise)
sunset_ist = fromUTCtoIST(sunset)

curr_time= datetime.now()
print("sunrise: ", sunrise_ist)
print("sunset: ", sunset_ist)
print("current time: ", curr_time)