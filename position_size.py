max_loss = float(input("Max loss: "))
drop = float(input("Possible drop %: "))

amount = max_loss / (drop / 100)
print("Invest:", round(amount, 2))
