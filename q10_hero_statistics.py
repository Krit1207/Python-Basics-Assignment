# Q10: Calculate hero win rates and group heroes by role.
heroes = {
    "Layla": {"role": "Marksman", "matches": 40, "wins": 26},
    "Tigreal": {"role": "Tank", "matches": 25, "wins": 12},
    "Gusion": {"role": "Assassin", "matches": 32, "wins": 21},
    "Miya": {"role": "Marksman", "matches": 18, "wins": 8},
}

best_hero = ""
best_win_rate = -1.0

for name, stats in heroes.items():
    role = stats["role"]
    win_rate = stats["wins"] / stats["matches"] * 100

    print(f"{name:<8} {role:<8} win rate {win_rate:.1f}%")

    if win_rate > best_win_rate:
        best_hero = name
        best_win_rate = win_rate

print(f"Best hero: {best_hero} ({best_win_rate:.1f}%)")

# Layla plays one more match and wins it.
heroes["Layla"]["matches"] += 1
heroes["Layla"]["wins"] += 1

heroes["Franco"] = {"role": "Tank", "matches": 5, "wins": 3}

heroes_by_role = {}
for name, stats in heroes.items():
    role = stats["role"]
    heroes_by_role.setdefault(role, []).append(name)

for role, names in heroes_by_role.items():
    print(f"{role}: {names}")

print(f"Layla now: {heroes['Layla']}")