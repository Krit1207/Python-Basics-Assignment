# Q6: Calculate future prices and compare nominal and real GDP growth.

def future_price(price, rate, years):
    for _ in range(years):
        price *= 1 + rate / 100
    return price


def future_price_rec(price, rate, years):
    if years == 0:
        return price

    new_price = price * (1 + rate / 100)
    return future_price_rec(new_price, rate, years - 1)


def growth_rate(old, new):
    return (new - old) / old * 100


momo_price = 150
annual_inflation = 6.5
years = 5

loop_price = future_price(momo_price, annual_inflation, years)
recursive_price = future_price_rec(momo_price, annual_inflation, years)

print(
    f"Momo plate Rs {momo_price} after {years} years "
    f"at {annual_inflation}%: {loop_price:.2f}"
)
print(f"Same answer with recursion: {recursive_price:.2f}")

gdp = {2021: 36.9, 2022: 39.5, 2023: 40.8, 2024: 42.9}
inflation = {2022: 7.7, 2023: 5.4, 2024: 4.1}

for year, inflation_rate in inflation.items():
    nominal_growth = growth_rate(gdp[year - 1], gdp[year])
    real_growth = nominal_growth - inflation_rate

    print(
        f"{year}: GDP growth {nominal_growth:.2f}%, "
        f"inflation {inflation_rate:.1f}%, real growth {real_growth:.2f}%"
    )