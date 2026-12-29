 # Empty dictionary
D = {}

# Homogeneous / simple dictionary (shown in screenshot)
D2 = {"Name": "Rahul", "Gender": "Male"}

# Duplicate keys -> most recent value wins
D2 = {"Name": "Rahul", "Name": "Rohit"}

# Tuple keys are valid (immutable); list keys raise TypeError (unhashable)
# D1 = {[1, 2, 3]: "Nitish"}  # TypeError: unhashable type: 'list'
D1 = {(1, 2, 3): "Nitish"}

# Nested / 2D dictionary (student record with marks)
D3 = {
    "Name": "Rohit",
    "College": "HIT",
    "Marks": {"M1": 56, "M2": 67, "DS": 54},
}

D2["Name"]          # Access by key
D3["Marks"]["DS"]   # Nested access
D2.get("Name")      # Safe lookup (works on 1D keys; less convenient for nested paths)

# Edit existing values
D2["Name"] = "Ankit"
D3["Marks"]["DS"] = 64

# Add new key-value pairs
D2["Age"] = 24
D3["Marks"]["ML"] = 80

# Delete items / clear / delete dictionary
del D2["Age"]
D2.clear()
# del D2          # Deletes the dictionary variable itself
# Loops (iterates over keys by default)
for i in D3:
    print(i, D3[i])

# Membership checks keys, not values
"Name" in D3        # True
"Rohit" in D3       # False

# Built-in functions
len(D3)
min(D3)
max(D3)
sorted(D3)
sorted(D3, reverse=True)

# Keys and values
D3.keys()
D3.values()