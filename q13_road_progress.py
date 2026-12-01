# Q13: Read road project data and write a CSV progress report.
import csv

roads = [
    ["Mid-Hill Link", "Kaski", 42, 120, 96, 85],
    ["Valley Ring Road", "Kathmandu", 27, 300, 210, 60],
    ["Terai Feeder", "Bara", 18, 40, 44, 100],
    ["Mountain Access", "Solukhumbu", 35, 150, 30, 15],
]

with open("roads.csv", "w", newline="", encoding="utf-8") as roads_file:
    writer = csv.writer(roads_file)
    writer.writerow(
        ["project", "district", "length_km", "budget_crore", "spent_crore", "progress"]
    )
    writer.writerows(roads)

report_rows = []

with open("roads.csv", "r", newline="", encoding="utf-8") as roads_file:
    reader = csv.DictReader(roads_file)

    for road in reader:
        length = float(road["length_km"])
        budget = float(road["budget_crore"])
        spent = float(road["spent_crore"])
        progress = int(road["progress"])

        cost_per_km = budget / length

        if progress == 100:
            status = "Completed"
        elif progress >= 50:
            status = "On track"
        else:
            status = "Delayed"

        over_budget = "YES" if spent > budget else "no"

        report_rows.append(
            [road["project"], road["district"], f"{cost_per_km:.2f}", status, over_budget]
        )

        print(
            f"{road['project']:<18} {cost_per_km:>5.2f} crore/km "
            f"{status:<9} over budget: {over_budget}"
        )

with open("roads_report.csv", "w", newline="", encoding="utf-8") as report_file:
    writer = csv.writer(report_file)
    writer.writerow(["project", "district", "cost_per_km", "status", "over_budget"])
    writer.writerows(report_rows)

print(f"Saved roads_report.csv with {len(report_rows)} projects")