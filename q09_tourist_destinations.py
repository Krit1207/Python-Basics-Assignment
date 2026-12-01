# Q9: Compare tourist destinations visited by three groups.
group_a = {"Kathmandu", "Pokhara", "Chitwan", "Lumbini"}
group_b = {"Kathmandu", "Pokhara", "Everest Base Camp", "Bandipur"}
group_c = {"Pokhara", "Rara Lake", "Lumbini"}

a_or_b = group_a | group_b
both_a_and_b = group_a & group_b
only_a = group_a - group_b
exactly_one = group_a ^ group_b
all_three = group_a & group_b & group_c

print("A or B:", ", ".join(sorted(a_or_b)))
print("Both A and B:", ", ".join(sorted(both_a_and_b)))
print("Only A:", ", ".join(sorted(only_a)))
print("A or B, not both:", ", ".join(sorted(exactly_one)))
print("All three groups:", ", ".join(sorted(all_three)))

group_c.add("Bandipur")
print("Has group C visited Bandipur?", "Bandipur" in group_c)

unique_places = group_a | group_b | group_c
print("Unique places:", len(unique_places))