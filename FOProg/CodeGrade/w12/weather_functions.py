import requests

def fetch_weather(latitude , longitude):
    URL = "https://api.open-meteo.com/v1/forecast"

    params ={
        "latitude": latitude,
        "longitude": longitude,
        "daily":"temperature_2m_min,temperature_2m_max",
        "timezone":"Europe/Helsinki",
        }

    try:
        response = requests.get(URL, params = params , timeout=10)
        response.raise_for_status()
        return response.json()
    except requests.exceptions.RequestException:
        return None


def get_days(data):
    dates = data["daily"]["time"]
    min_temps = data["daily"]["temperature_2m_min"]
    max_temps = data["daily"]["temperature_2m_max"]

    days =[]

    for i in range(len(dates)):
        day = (dates[i],min_temps[i], max_temps[i])
        days.append(day)
    return days

def count_frost_days(days):
    count = 0
    for day in days:
        if day[1]<0:
            count+= 1
    return count

def warmest_day(days):
    warmest = days[0]

    for day in days:
        if day[2]> warmest[2]:
            warmest = day
    return warmest

def  format_day(day):
    date = day[0]
    min_temp = day[1]
    max_temp = day[2]
    return f"{date}: min {min_temp:.1f}, max {max_temp:.1f}"


























    
