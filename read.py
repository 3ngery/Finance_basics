import csv
from pathlib import Path

file_path = Path(__file__).parent / "prices.csv"
prices = []

with open(file_path, encoding="utf-8-sig") as file:
    for row in csv.DictReader(file):
        prices.append(float(row["Price"]))

print(prices)

for i in range(1, len(prices)):
    result = (prices[i] - prices[i - 1]) / prices[i - 1]

    if result > 0:
        status = "Profit"
    elif result < 0:
        status = "Loss"
    else:
        status = "No change"

    print("Day", i + 1, ":", round(result * 100, 2), "%", status)
    total = (prices[-1] - prices[0]) / prices[0]
print("Total return:", round(total * 100, 2), "%")
money = 1000

for i in range(1, len(prices)):
    result = (prices[i] - prices[i - 1]) / prices[i - 1]
    money = money * (1 + result)

print("Final money:", round(money, 2))
import matplotlib.pyplot as plt

days = range(1, len(prices) + 1)

plt.plot(days, prices, marker="o")
plt.title("Stock Price")
plt.xlabel("Day")
plt.ylabel("Price")
plt.xticks(days)
plt.grid(True)
returns = []

for i in range(1, len(prices)):
    result = (prices[i] - prices[i - 1]) / prices[i - 1]
    returns.append(result * 100)

average = sum(returns) / len(returns)
print("Average return:", round(average, 2), "%")
import statistics

volatility = statistics.stdev(returns)
print("Volatility:", round(volatility, 2), "%")
plt.show()