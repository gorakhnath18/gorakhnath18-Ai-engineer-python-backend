# Return Multiple Values

#What does returning multiple values mean
def add(a, b):
    return a + b
result = add(10, 20)
print(result)

def calculate_result(maths, science, english):

    total = maths + science + english

    percentage = total / 3

    if percentage >= 40:
        result = "Pass"
    else:
        result = "Fail"

    return total, percentage, result


total, percentage, result = calculate_result(80, 75, 90)

print("Total Marks:", total)
print("Percentage:", percentage)
print("Result:", result)


"""
Suppose tum ek e-commerce application bana rahe ho.

Ek function ko calculate karna hai:
- Product price
- GST
- Discount
- Final amount
"""
def calculate_order(price, discount_percent, gst_percent):

    discount = price * discount_percent / 100

    discounted_price = price - discount

    gst = discounted_price * gst_percent / 100

    final_amount = discounted_price + gst

    return discount, gst, final_amount


discount, gst, final_amount = calculate_order(1000, 10, 18)

print("Discount:", discount)
print("GST:", gst)
print("Final Amount:", final_amount)

