set_a = {1, 2, 3}
set_b = {4, 5, 6}

print("Are the sets disjoint?", set_a.isdisjoint(set_b))

# Testing with overlapping sets
set_c = {3, 4, 5}
print("Are set_a and set_c disjoint?", set_a.isdisjoint(set_c))