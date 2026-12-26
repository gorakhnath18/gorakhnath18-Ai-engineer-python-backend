
item1 = ("Apple", 0.5, 4)  # 4 apples at $0.5 each
item2 = ("Banana", 0.3, 6)  # 6 bananas at $0.3 each
item3 = ("Orange", 0.7, 3)  # 3 oranges at $0.7 each
item4 = ("Milk", 1.5, 2)    # 2 bottles of milk at $1.5 each
items = [item1, item2, item3, item4]
total_bill = sum(price * quantity for _, price, quantity in items)

print("Total Bill:", total_bill)
