# Q12: Write and read a farm activity log.
filename = "farm_log.txt"

with open(filename, "w", encoding="utf-8") as log_file:
    log_file.write("2026-11-01,Tomato,Watering,2\n")
    log_file.write("2026-11-01,Cauliflower,Weeding,3\n")
    log_file.write("2026-11-02,Tomato,Fertilizer,1\n")
    log_file.write("2026-11-03,Cauliflower,Harvest,4\n")

with open(filename, "a", encoding="utf-8") as log_file:
    log_file.write("2026-11-04,Tomato,Harvest,5\n")

hours_per_crop = {}
harvest_days = []

with open(filename, "r", encoding="utf-8") as log_file:
    for line in log_file:
        date, crop, activity, hours = line.strip().split(",")
        hours_per_crop[crop] = hours_per_crop.get(crop, 0) + int(hours)

        if activity == "Harvest":
            harvest_days.append(f"{date} {crop}")

with open(filename, "r", encoding="utf-8") as log_file:
    entry_count = len(log_file.readlines())

print(f"Hours per crop: {hours_per_crop}")
print(f"Harvest days: {harvest_days}")
print(f"Entries in log: {entry_count}")