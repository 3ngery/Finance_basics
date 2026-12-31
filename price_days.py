prices = [100, 110, 99, 120]

for i in range(1, len(prices)):
    old_price = prices[i - 1]
    new_price = prices[i]
    result = (new_price - old_price) / old_price
    print("Day", i + 1, ":", round(result * 100, 2), "%")