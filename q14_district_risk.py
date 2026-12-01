# Q14: Read district data and save flood and fire risk results.
import json


def main():
    districts = [
        {"name": "Sunsari", "rain_mm": 145, "temp_c": 31, "humidity": 85},
        {"name": "Dang", "rain_mm": 10, "temp_c": 36, "humidity": 22},
        {"name": "Kaski", "rain_mm": "NA", "temp_c": 24, "humidity": 70},
        {"name": "Jumla", "rain_mm": 5, "temp_c": 12},
        {"name": "Chitwan", "rain_mm": 70, "temp_c": 33, "humidity": 28},
    ]

    with open("districts.json", "w", encoding="utf-8") as file:
        json.dump(districts, file, indent=4)

    try:
        with open("districts.json", "r", encoding="utf-8") as file:
            records = json.load(file)
    except FileNotFoundError:
        print("Could not find districts.json.")
        return
    except json.JSONDecodeError:
        print("districts.json contains invalid JSON.")
        return

    results = []

    for district in records:
        name = district.get("name", "unknown district")

        try:
            rain_value = district["rain_mm"]
            rainfall = float(rain_value)
            temperature = district["temp_c"]
            humidity = district["humidity"]
        except ValueError:
            print(f"Skipped {name}: rain value {rain_value!r} is not a number")
            continue
        except KeyError as error:
            print(f"Skipped {name}: missing {error.args[0]!r}")
            continue

        if rainfall >= 100:
            flood_risk = "High"
        elif rainfall >= 50:
            flood_risk = "Medium"
        else:
            flood_risk = "Low"

        fire_risk = "High" if temperature > 30 and humidity < 30 else "Low"

        results.append({
            "district": name,
            "flood_risk": flood_risk,
            "fire_risk": fire_risk,
        })

    with open("risk_summary.json", "w", encoding="utf-8") as file:
        json.dump(results, file, indent=4)

    for result in results:
        print(result)

    print(f"Saved {len(results)} districts to risk_summary.json")


if __name__ == "__main__":
    main()