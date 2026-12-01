# Q4: Simulate lake levels and issue a warning and danger alert.
level = 17.2
rise = 0.3
hour = 0
warning_printed = False

while level < 24.0:
    hour += 1
    level = round(level + rise, 1)
    print(f"Hour {hour}: {level:.1f} m")

    if level >= 20.0 and not warning_printed:
        print("  WARNING: level crossed 20.0 m - alert villages")
        warning_printed = True

    if hour == 48:
        break

    rise = round(rise + 0.2, 1)

if level >= 24.0:
    print(f"DANGER level reached after {hour} hours - EVACUATE")
else:
    print("Danger level was not reached within 48 hours.")