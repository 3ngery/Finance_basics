old_price = float(input("Old price: "))
new_price = float(input("New price: "))

result = (new_price - old_price) / old_price
print(result * 100, "%")

if result > 0:
    print("Profit")
elif result < 0:
    print("Loss")
else:
    print("No change")
    