stock_prices ={
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130
}
portfolio = {}
print("Welcome to the Portfolio Tracker!")
print("Available stocks:")
print("AAPL,TSLA,GOOGL,AMZN")
print("Enter stock details (type 'done' to finish) below")
while True:
    stock = input("Stock symbol: ").upper()
    if stock == "DONE":
        break

    if stock not in stock_prices:
        print("Stock not found in price list. Try again.")
        print("Available stocks:")
        print("AAPL,TSLA,GOOGL,AMZN")
        continue

    quantity = int(input("Quantity: "))
    portfolio[stock] = portfolio.get(stock, 0) + quantity
total_value = 0
print("\n--- Portfolio Summary ---")
for stock, qty in portfolio.items():
    price = stock_prices[stock]
    value = qty * price
    total_value += value
    print(f"{stock}: {qty} shares × ${price} = ${value}")
print(f"\nTotal Investment Value: ${total_value}")
save = input("\nSave result to a file? (yes/no): ").lower()
if save == "yes":
    filename = "portfolio.txt"
    with open(filename, "w") as f:
        f.write("--- Portfolio Summary ---\n")
        for stock, qty in portfolio.items():
            price = stock_prices[stock]
            value = qty * price
            f.write(f"{stock}: {qty} shares × ${price} = ${value}\n")
        f.write(f"\nTotal Investment Value: ${total_value}\n")

    print(f"Saved to {filename}")
