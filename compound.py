price = float(input("Price: "))
rate = float(input("Yearly increase %: "))
years = int(input("Years: "))

for year in range(1, years + 1):
    price = price * (1 + rate / 100)
    print("Year", year, ":", round(price, 2))
