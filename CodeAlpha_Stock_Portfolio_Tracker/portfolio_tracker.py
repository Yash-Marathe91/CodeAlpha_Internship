import csv
import os
from datetime import datetime
from stock_data import STOCK_PRICES

class PortfolioTracker:
    def __init__(self):
        self.portfolio = {}
        
    def display_available_stocks(self):
        """Displays the list of available stocks and their current prices."""
        print("\n" + "="*40)
        print(" AVAILABLE STOCKS & PRICES ")
        print("="*40)
        for ticker, price in STOCK_PRICES.items():
            print(f"{ticker:<10} : ${price:>8.2f}")
        print("="*40 + "\n")

    def add_stock(self):
        """Prompts the user to add a stock to their portfolio."""
        ticker = input("Enter the stock ticker symbol (e.g., AAPL): ").upper().strip()
        
        if ticker not in STOCK_PRICES:
            print(f"Error: Stock '{ticker}' is not available in our database.")
            return

        try:
            quantity_str = input(f"Enter the quantity of {ticker} shares: ").strip()
            quantity = float(quantity_str)
            if quantity <= 0:
                print("Error: Quantity must be greater than zero.")
                return
                
            # Update portfolio
            if ticker in self.portfolio:
                self.portfolio[ticker] += quantity
            else:
                self.portfolio[ticker] = quantity
                
            print(f"Successfully added {quantity} shares of {ticker} to your portfolio.")
            
        except ValueError:
            print("Error: Invalid quantity. Please enter a numerical value.")

    def calculate_total_investment(self):
        """Calculates and displays the total value of the portfolio."""
        if not self.portfolio:
            print("\nYour portfolio is currently empty.")
            return 0.0

        print("\n" + "="*40)
        print(" YOUR PORTFOLIO SUMMARY ")
        print("="*40)
        print(f"{'Stock':<10} | {'Qty':<8} | {'Price':<10} | {'Total Value'}")
        print("-" * 40)
        
        total_investment = 0.0
        
        for ticker, quantity in self.portfolio.items():
            current_price = STOCK_PRICES[ticker]
            value = quantity * current_price
            total_investment += value
            print(f"{ticker:<10} | {quantity:<8.2f} | ${current_price:<9.2f} | ${value:.2f}")
            
        print("-" * 40)
        print(f"TOTAL INVESTMENT VALUE: ${total_investment:.2f}")
        print("="*40 + "\n")
        
        return total_investment

    def save_portfolio(self):
        """Saves the current portfolio and its value to a CSV file."""
        if not self.portfolio:
            print("Cannot save an empty portfolio.")
            return

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"portfolio_summary_{timestamp}.csv"
        
        try:
            with open(filename, mode='w', newline='') as file:
                writer = csv.writer(file)
                writer.writerow(["Stock Ticker", "Quantity", "Current Price", "Total Value"])
                
                total_investment = 0.0
                for ticker, quantity in self.portfolio.items():
                    current_price = STOCK_PRICES[ticker]
                    value = quantity * current_price
                    total_investment += value
                    writer.writerow([ticker, quantity, current_price, round(value, 2)])
                
                writer.writerow([])
                writer.writerow(["Total Portfolio Value", "", "", round(total_investment, 2)])
                
            print(f"Portfolio successfully saved to {os.path.abspath(filename)}")
        except Exception as e:
            print(f"An error occurred while saving the file: {e}")

    def run(self):
        """Main loop for the portfolio tracker."""
        print("\nWelcome to the CodeAlpha Stock Portfolio Tracker!")
        
        while True:
            print("\n" + "-"*30)
            print(" MAIN MENU ")
            print("-"*30)
            print("1. View available stocks")
            print("2. Add stock to portfolio")
            print("3. View portfolio and total investment")
            print("4. Save portfolio to file (CSV)")
            print("5. Exit")
            print("-"*30)
            
            choice = input("Enter your choice (1-5): ").strip()
            
            if choice == '1':
                self.display_available_stocks()
            elif choice == '2':
                self.add_stock()
            elif choice == '3':
                self.calculate_total_investment()
            elif choice == '4':
                self.save_portfolio()
            elif choice == '5':
                print("Thank you for using the Stock Portfolio Tracker. Goodbye!")
                break
            else:
                print("Invalid choice. Please enter a number between 1 and 5.")
