import statistics

def get_returns(prices):
    returns = []
    for i in range(1, len(prices)):
        result = (prices[i] - prices[i - 1]) / prices[i - 1]
        returns.append(result * 100)
    return returns

stock_a = [100, 102, 101, 104, 106]
stock_b = [100, 115, 95, 120, 106]

for name, prices in [("A", stock_a), ("B", stock_b)]:
    returns = get_returns(prices)
    total = (prices[-1] - prices[0]) / prices[0] * 100
    print("Stock", name)
    print("  Total return:", round(total, 2), "%")
    print("  Volatility:", round(statistics.stdev(returns), 2), "%")
    average = sum(returns) / len(returns)
    ratio = average / statistics.stdev(returns)
    print("  Average return:", round(average, 2), "%")
    print("  Return / Risk:", round(ratio, 2))