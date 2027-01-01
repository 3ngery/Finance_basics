future = float(input("Future amount: "))
rate = float(input("Yearly return %: "))
years = int(input("Years: "))

present = future
for year in range(years):
    present = present / (1 + rate / 100)

print("Present value:", round(present, 2))
print("Difference:", round(future - present, 2))
