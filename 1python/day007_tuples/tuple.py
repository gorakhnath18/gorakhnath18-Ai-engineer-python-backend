# Tuple practice

# Create tuples
empty_tuple = ()
single_item_tuple = ("apple",)
numbers = (1, 2, 3, 4, 5)
mixed_tuple = ("John", 25, 5.8, True)
nested_tuple = ((1, 2), (3, 4), (5, 6))
tuple_from_list = tuple([10, 20, 30])

print("Empty tuple:", empty_tuple)
print("Single-item tuple:", single_item_tuple)
print("Numbers:", numbers)
print("Mixed tuple:", mixed_tuple)
print("Nested tuple:", nested_tuple)
print("Tuple from list:", tuple_from_list)

# Access tuple items
print("\nAccess")
print("First number:", numbers[0])
print("Last number:", numbers[-1])
print("Slice:", numbers[1:4])
print("Nested value:", nested_tuple[1][0])

# Add items
print("\nAdd")
numbers = numbers + (6, 7)
print("After concatenation:", numbers)
numbers = numbers[:3] + ("new",) + numbers[3:]
print("After insertion:", numbers)

# Delete items
print("\nDelete")
numbers = numbers[:2] + numbers[3:]
print("After deleting one item:", numbers)

# Tuple operations
print("\nOperations")
print("Concatenation:", (1, 2) + (3, 4))
print("Repetition:", ("Python",) * 3)
print("Membership:", 3 in numbers)
print("Comparison:", (1, 2) < (1, 3))
print("Unpacking:", end=" ")
first, second, *remaining = numbers
print(first, second, remaining)

# Tuple functions
print("\nFunctions")
sample = (4, 1, 8, 2, 8)
print("Length:", len(sample))
print("Maximum:", max(sample))
print("Minimum:", min(sample))
print("Sum:", sum(sample))
print("Count of 8:", sample.count(8))
print("Index of 2:", sample.index(2))
print("Sorted:", sorted(sample))
print("Reversed:", tuple(reversed(sample)))