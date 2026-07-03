# Stock Portfolio Tracker

# Dictionary containing stock prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330,
    "AMZN": 145
}

# Variable to store total investment
total_investment = 0

# List to store investment details
portfolio = []

print("========== Stock Portfolio Tracker ==========\n")

print("Available Stocks:")
for stock in stock_prices:
    print(stock)

choice = "yes"

while choice == "yes":

    # Take stock name from user
    stock_name = input("\nEnter Stock Name: ").upper()

    # Check whether stock exists
    if stock_name in stock_prices:

        # Take quantity
        quantity = int(input("Enter Quantity: "))

        # Get stock price
        price = stock_prices[stock_name]

        # Calculate investment
        investment = price * quantity

        # Add to total investment
        total_investment += investment

        # Store details
        portfolio.append((stock_name, quantity, price, investment))

        print(f"Investment in {stock_name}: {investment}")

    else:
        print("Invalid Stock Name!")

    # Ask user whether to continue
    choice = input("\nDo you want to add another stock? (yes/no): ").lower()

print("\n========== Investment Summary ==========")

for item in portfolio:
    stock_name, quantity, price, investment = item
    print(f"{stock_name} : {quantity} x {price} = {investment}")

print("----------------------------------------")
print(f"Total Investment = {total_investment}")

# Save report to a text file
with open("investment_report.txt", "w") as file:

    file.write("Stock Portfolio Report\n")
    file.write("=============================\n\n")

    for item in portfolio:
        stock_name, quantity, price, investment = item
        file.write(f"{stock_name} : {quantity} x {price} = {investment}\n")

    file.write("\n")
    file.write(f"Total Investment = {total_investment}")

print("\nReport saved successfully as investment_report.txt")
