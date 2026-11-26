
import csv
from datetime import datetime

# Stock Portfolio Tracker
# Sample stock prices (not live market prices)

stock_prices = {
    "AAPL": 180.00,
    "TSLA": 250.00,
    "GOOGL": 140.00,
    "MSFT": 420.00,
    "AMZN": 175.00,
    "NVDA": 120.00,
    "META": 500.00
}

portfolio = []

def display_stocks():
    print("\n" + "=" * 55)
    print("              AVAILABLE STOCKS")
    print("=" * 55)
    print(f"{'STOCK':<15}{'PRICE ($)':>15}")
    print("-" * 55)

    for stock, price in stock_prices.items():
        print(f"{stock:<15}{price:>15.2f}")

    print("=" * 55)


def add_stock():
    stock = input("\nEnter stock symbol: ").upper().strip()

    if stock not in stock_prices:
        print("Invalid stock symbol! Please choose from the list.")
        return

    try:
        quantity = int(input("Enter quantity: "))

        if quantity <= 0:
            print("Quantity must be greater than zero.")
            return

    except ValueError:
        print("Please enter a valid whole number.")
        return

    price = stock_prices[stock]
    investment = price * quantity

    portfolio.append({
        "stock": stock,
        "quantity": quantity,
        "price": price,
        "investment": investment
    })

    print("\nStock added successfully!")
    print(f"Stock: {stock}")
    print(f"Quantity: {quantity}")
    print(f"Investment: ${investment:,.2f}")


def view_portfolio():
    if not portfolio:
        print("\nYour portfolio is empty!")
        return

    print("\n" + "=" * 75)
    print("                     YOUR STOCK PORTFOLIO")
    print("=" * 75)
    print(f"{'STOCK':<12}{'QUANTITY':>12}{'PRICE ($)':>18}{'TOTAL ($)':>18}")
    print("-" * 75)

    total = 0

    for item in portfolio:
        print(
            f"{item['stock']:<12}"
            f"{item['quantity']:>12}"
            f"{item['price']:>18,.2f}"
            f"{item['investment']:>18,.2f}"
        )
        total += item["investment"]

    print("-" * 75)
    print(f"{'TOTAL INVESTMENT':>42} ${total:,.2f}")
    print("=" * 75)


def save_report():
    if not portfolio:
        print("\nNo portfolio data available to save!")
        return

    filename = "portfolio_report.csv"

    try:
        with open(filename, "w", newline="") as file:
            writer = csv.writer(file)

            writer.writerow([
                "Stock",
                "Quantity",
                "Price per Share ($)",
                "Total Investment ($)"
            ])

            for item in portfolio:
                writer.writerow([
                    item["stock"],
                    item["quantity"],
                    item["price"],
                    item["investment"]
                ])

            writer.writerow([])
            writer.writerow([
                "TOTAL",
                "",
                "",
                sum(item["investment"] for item in portfolio)
            ])

        print(f"\nReport saved successfully as {filename}!")

    except OSError as error:
        print(f"Unable to save report: {error}")


def main():
    print("\n" + "*" * 55)
    print("          WELCOME TO STOCK PORTFOLIO TRACKER")
    print("*" * 55)
    print("Manage your stock investments easily!")

    while True:
        print("\n--------------- MAIN MENU ---------------")
        print("1. View Available Stocks")
        print("2. Add Stock to Portfolio")
        print("3. View My Portfolio")
        print("4. Save Portfolio Report")
        print("5. Exit")
        print("-----------------------------------------")

        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            display_stocks()

        elif choice == "2":
            add_stock()

        elif choice == "3":
            view_portfolio()

        elif choice == "4":
            save_report()

        elif choice == "5":
            print("\nThank you for using Stock Portfolio Tracker!")
            print("Have a great day!")
            break

        else:
            print("\nInvalid choice! Please select between 1 and 5.")


if __name__ == "__main__":
    main()
