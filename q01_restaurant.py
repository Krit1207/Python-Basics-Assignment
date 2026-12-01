# Q1: Calculate and split the restaurant bill.
momo_price = 180
momo_plates = 2

momo_cost = momo_price * momo_plates
thakali_price = 450
thakali_sets = 1
lassi_price = 120
lassi_glasses = 3

thakali_cost = thakali_price * thakali_sets
lassi_cost = lassi_price * lassi_glasses

subtotal = momo_cost + thakali_cost + lassi_cost
print(f"Subtotal: Rs {subtotal:.2f}")
service_rate = 0.10
service_charge = subtotal * service_rate
print(f"Service (10%): Rs {service_charge:.2f}")
amount_before_vat = subtotal + service_charge
vat_rate = 0.13
vat = amount_before_vat * vat_rate

print(f"VAT (13%): Rs {vat:.2f}")
grand_total = amount_before_vat + vat
print(f"Grand total: Rs {grand_total:.2f}")
number_of_friends = 3
share_per_friend = grand_total / number_of_friends

print(f"Each friend: Rs {share_per_friend:.2f}")
note_value = 500
full_notes = int(grand_total // note_value)
remaining_amount = grand_total % note_value

print(f"Rs 500 notes needed: {full_notes} | remaining Rs {remaining_amount:.2f}")
print(type(subtotal), type(grand_total))