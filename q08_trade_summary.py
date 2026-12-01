# Q8: Summarise imports, exports, and trading partners.
trade = [
    ("Carpet", "USA", "export", 12.5),
    ("Petroleum", "India", "import", 210.0),
    ("Tea", "India", "export", 8.2),
    ("Pashmina", "UK", "export", 6.1),
    ("Vehicles", "Japan", "import", 45.3),
    ("Cardamom", "India", "export", 9.7),
]

total_exports = 0.0
total_imports = 0.0
top_export_product = ""
top_export_value = 0.0
trading_partners = set()
india_deals = 0

for product, country, kind, value in trade:
    trading_partners.add(country)

    if country == "India":
        india_deals += 1

    if kind == "export":
        total_exports += value

        if value > top_export_value:
            top_export_product = product
            top_export_value = value
    elif kind == "import":
        total_imports += value

trade_balance = total_exports - total_imports

print(f"Exports: {total_exports:.1f} M USD, Imports: {total_imports:.1f} M USD")
print(f"Trade balance: {trade_balance:.1f} M USD")
print(f"Top export: {top_export_product} {top_export_value:.1f}")
print(f"Trading partners: {sorted(trading_partners)}")
print(f"First record: {trade[0]} -> product: {trade[0][0]}")
print(f"Deals with India: {india_deals}")

# trade[0][3] = 15 would raise a TypeError because tuples are immutable.
# trade[0][3] accesses the value inside the first tuple.