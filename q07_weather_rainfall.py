# Q7: Summarise daily temperatures and rainfall.
temps = [18.5, 21.0, 22.4, 19.8, 24.1, 25.3, 20.2]
rain = [0, 12.5, 70.2, 118.0, 3.4, 0, 66.0]

average_temp = sum(temps) / len(temps)
hottest_temp = max(temps)
hottest_day = temps.index(hottest_temp) + 1

print(f"Average temperature: {average_temp:.2f} C")
print(f"Hottest: {hottest_temp:.1f} C on day {hottest_day}")
print(f"Sorted: {sorted(temps)}")
print(f"Last 3 days: {temps[-3:]}")

above_average_days = [
    day for day, temp in enumerate(temps, start=1) if temp > average_temp
]
heavy_rain_days = [
    day for day, amount in enumerate(rain, start=1) if amount >= 64.5
]

print(f"Days above average: {above_average_days}")
print(f"Heavy rain days (>= 64.5 mm): {heavy_rain_days}")
print(f"Dry days: {rain.count(0)} | total rain: {sum(rain):.1f} mm")

temps.append(23.0)
rain.append(80.5)

wettest_rain = max(rain)
wettest_day = rain.index(wettest_rain) + 1
print(f"After adding day 8: {len(temps)} days, wettest: {wettest_rain:.1f} mm on day {wettest_day}")