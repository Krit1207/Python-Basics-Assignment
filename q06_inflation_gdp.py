def future_price(price, rate, years):
    for _ in range(years):
        price = price * (1 + rate / 100)
    return price


def future_price_rec(price, rate, years):
    if years == 0:
        return price

    new_price = price * (1 + rate / 100)
    return future_price_rec(new_price, rate, years - 1)


def growth_rate(old, new):
    return (new - old) / old * 100


# Calculate the price of a momo plate after five years.
loop_price = future_price(150, 6.5, 5)
recursive_price = future_price_rec(150, 6.5, 5)

print(f"Future price using a loop: Rs {loop_price:.2f}")
print(f"Future price using recursion: Rs {recursive_price:.2f}")

# Compare each year's GDP with the previous year's GDP.
gdp = {2021: 36.9, 2022: 39.5, 2023: 40.8, 2024: 42.9}
inflation = {2022: 7.7, 2023: 5.4, 2024: 4.1}

print()
for year in inflation:
    nominal_growth = growth_rate(gdp[year - 1], gdp[year])
    real_growth = nominal_growth - inflation[year]

    print(f"{year}: GDP growth {nominal_growth:.2f}% | Real growth {real_growth:.2f}%")