stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 140,
    "MSFT": 320
}

total_investment = 0

print("=== STOCK PORTFOLIO TRACKER ===")

n = int(input("How many stocks do you own? "))

for i in range(n):
    stock = input("Enter stock name: ").upper()

    if stock in stocks:
        quantity = int(input("Enter quantity: "))

        investment = stocks[stock] * quantity
        total_investment += investment

        print(f"{stock}: ${investment}")

    else:
        print("Stock not found!")

print("\nTotal Investment Value = $", total_investment)

save = input("Save report to file? (y/n): ")

if save.lower() == 'y':
    with open("portfolio.txt", "w") as file:
        file.write(f"Total Investment = ${total_investment}")

    print("Report saved in portfolio.txt")