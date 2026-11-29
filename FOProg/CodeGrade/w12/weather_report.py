# Exercise 12.1 - Weather Report program
# GIVEN FILE: you don't need to change this file, and you don't submit it.
#
# This program uses the functions in YOUR file weather_functions.py.
# Put both files in the same folder and run:
#     python weather_report.py

from weather_functions import fetch_weather, get_days, count_frost_days, warmest_day, format_day

LATITUDE = 61.06
LONGITUDE = 28.19
CITY = "Lappeenranta"


def main():
    data = fetch_weather(LATITUDE, LONGITUDE)
    if data == None:
        print("Could not fetch the weather. Check your internet connection.")
        return

    days = get_days(data)
    print(f"Weather forecast for {CITY}")
    for day in days:
        print(format_day(day))
    print(f"Frost days: {count_frost_days(days)}")

    warmest = warmest_day(days)
    print(f"Warmest day: {warmest[0]} ({warmest[2]:.1f})")


if __name__ == "__main__":
    main()