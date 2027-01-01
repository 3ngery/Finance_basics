trades = int(input("Number of trades: "))
wins = int(input("Winning trades: "))
risk = float(input("Loss per losing trade: "))
reward = float(input("Profit per winning trade: "))

profit = wins * reward
loss = (trades - wins) * risk
net = profit - loss

print("Profit:", profit)
print("Loss:", loss)
print("Net:", net)
print("Break-even win rate:", round(risk / (risk + reward) * 100, 2), "%")
