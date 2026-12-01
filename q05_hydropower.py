# Q5: Calculate hydropower output, daily energy, and plant size.
def power_kw(flow, head, efficiency=0.85):
    return 9.81 * flow * head * efficiency


def daily_energy_mwh(power, hours=24):
    return power * hours / 1000


def plant_type(power):
    if power < 100:
        return "Micro"
    elif power < 1000:
        return "Mini"
    elif power < 10000:
        return "Small"
    else:
        return "Large"


plants = [
    ("Upper Valley", 12.0, 140),
    ("Hill Stream", 0.5, 30),
    ("Village Micro", 0.08, 25),
]

for name, flow, head in plants:
    power = power_kw(flow, head)
    energy = daily_energy_mwh(power)
    category = plant_type(power)

    print(f"{name:<15} {power:>8.1f} kW {category:<5} {energy:>7.2f} MWh/day")

village_power = power_kw(0.08, 25, efficiency=0.70)
print(f"Village Micro at 70% efficiency: {village_power:.1f} kW")