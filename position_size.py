account = float(input("Account size: "))
drop = float(input("Possible drop %: "))
price = float(input("Share price: "))

max_loss = account * 0.01
amount = max_loss / (drop / 100)
amount = min(amount, account)
shares = int(amount // price)

print("Max loss:", round(max_loss, 2))
print("Amount:", round(amount, 2))
print("Shares:", shares)
