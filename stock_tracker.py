import csv
import os

# Predefined Stock Prices
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 170,
    "MSFT": 420,
    "AMZN": 190,
    "NVDA": 900
}

portfolio = []

# Create reports folder
if not os.path.exists("reports"):
    os.makedirs("reports")


# -----------------------------
# Add Stock
# -----------------------------
def add_stock():

    print("\nAvailable Stocks:")
    for stock, price in stock_prices.items():
        print(f"{stock} : ${price}")

    stock = input("\nEnter Stock Symbol: ").upper()

    if stock not in stock_prices:
        print("❌ Invalid Stock Symbol!")
        return

    try:
        quantity = int(input("Enter Quantity: "))

        buy_price = float(
            input("Enter Purchase Price Per Share: ")
        )

        current_price = stock_prices[stock]

        investment = quantity * buy_price

        current_value = quantity * current_price

        profit_loss = current_value - investment

        portfolio.append({
            "Stock": stock,
            "Quantity": quantity,
            "Buy Price": buy_price,
            "Current Price": current_price,
            "Investment": investment,
            "Current Value": current_value,
            "Profit/Loss": profit_loss
        })

        print("\n✅ Stock Added Successfully!")

    except ValueError:
        print("❌ Please enter valid numbers.")


# -----------------------------
# View Portfolio
# -----------------------------
def view_portfolio():

    if len(portfolio) == 0:
        print("\nPortfolio is Empty!")
        return

    total_investment = 0
    total_current_value = 0
    total_profit_loss = 0

    print("\n========== PORTFOLIO ==========")

    for stock in portfolio:

        print(
            f"\nStock : {stock['Stock']}"
        )
        print(
            f"Quantity : {stock['Quantity']}"
        )
        print(
            f"Buy Price : ${stock['Buy Price']}"
        )
        print(
            f"Current Price : ${stock['Current Price']}"
        )
        print(
            f"Investment : ${stock['Investment']}"
        )
        print(
            f"Current Value : ${stock['Current Value']}"
        )
        print(
            f"Profit/Loss : ${stock['Profit/Loss']}"
        )

        total_investment += stock["Investment"]
        total_current_value += stock["Current Value"]
        total_profit_loss += stock["Profit/Loss"]

    print("\n===============================")
    print(f"Total Investment : ${total_investment}")
    print(f"Current Value    : ${total_current_value}")
    print(f"Profit/Loss      : ${total_profit_loss}")
    print("===============================")


# -----------------------------
# Analytics
# -----------------------------
def portfolio_analytics():

    if len(portfolio) == 0:
        print("\nPortfolio is Empty!")
        return

    print("\n===== PORTFOLIO ANALYTICS =====")

    highest = max(
        portfolio,
        key=lambda x: x["Current Value"]
    )

    lowest = min(
        portfolio,
        key=lambda x: x["Current Value"]
    )

    print(
        f"\nHighest Value Stock : {highest['Stock']}"
    )

    print(
        f"Current Value : ${highest['Current Value']}"
    )

    print(
        f"\nLowest Value Stock : {lowest['Stock']}"
    )

    print(
        f"Current Value : ${lowest['Current Value']}"
    )


# -----------------------------
# Save Report
# -----------------------------
def save_report():

    if len(portfolio) == 0:
        print("\nPortfolio is Empty!")
        return

    file_path = "reports/portfolio_report.csv"

    with open(
        file_path,
        "w",
        newline=""
    ) as file:

        writer = csv.writer(file)

        writer.writerow([
            "Stock",
            "Quantity",
            "Buy Price",
            "Current Price",
            "Investment",
            "Current Value",
            "Profit/Loss"
        ])

        for stock in portfolio:

            writer.writerow([
                stock["Stock"],
                stock["Quantity"],
                stock["Buy Price"],
                stock["Current Price"],
                stock["Investment"],
                stock["Current Value"],
                stock["Profit/Loss"]
            ])

    print(
        f"\n✅ Report Saved Successfully!"
    )
    print(
        f"Location: {file_path}"
    )


# -----------------------------
# Main Menu
# -----------------------------
while True:

    print("\n")
    print("=" * 40)
    print(" SMART STOCK PORTFOLIO TRACKER ")
    print("=" * 40)

    print("1. Add Stock")
    print("2. View Portfolio")
    print("3. Portfolio Analytics")
    print("4. Save Report")
    print("5. Exit")

    choice = input("\nEnter Choice: ")

    if choice == "1":
        add_stock()

    elif choice == "2":
        view_portfolio()

    elif choice == "3":
        portfolio_analytics()

    elif choice == "4":
        save_report()

    elif choice == "5":
        print("\nThank You!")
        break

    else:
        print("\n❌ Invalid Choice!")