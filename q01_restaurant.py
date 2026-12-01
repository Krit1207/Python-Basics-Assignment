# Q1: Calculate and split a restaurant bill.

momo_price = 180
momo_plates = 2
thakali_price = 450
thakali_sets = 1
lassi_price = 120
lassi_glasses = 3

service_rate = 0.10
vat_rate = 0.13
number_of_friends = 3
note_value = 500

subtotal = (
    momo_price * momo_plates
    + thakali_price * thakali_sets
    + lassi_price * lassi_glasses
)
service_charge = subtotal * service_rate
amount_before_vat = subtotal + service_charge
vat = amount_before_vat * vat_rate
grand_total = amount_before_vat + vat
share_per_friend = grand_total / number_of_friends

full_notes = int(grand_total // note_value)
remaining_amount = grand_total % note_value

print(f"Subtotal: Rs {subtotal:.2f}")
print(f"Service (10%): Rs {service_charge:.2f}")
print(f"VAT (13%): Rs {vat:.2f}")
print(f"Grand total: Rs {grand_total:.2f}")
print(f"Each friend: Rs {share_per_friend:.2f}")
print(f"Rs 500 notes needed: {full_notes} | remaining Rs {remaining_amount:.2f}")

# The subtotal is an int because prices and quantities are integers.
# The grand total is a float because the service and VAT rates are floats.
print(type(subtotal), type(grand_total))