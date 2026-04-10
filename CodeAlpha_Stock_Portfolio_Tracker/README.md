# CodeAlpha Stock Portfolio Tracker

A professional, console-based Stock Portfolio Tracker built for the CodeAlpha internship program. This project allows users to manage a virtual stock portfolio, calculate total investments using simulated market data, and export their portfolio summaries to CSV files.

## Features
- **Interactive CLI Menu**: A clean, easy-to-use text interface.
- **Stock Management**: Users can view available stocks and add specific quantities to their portfolio.
- **Dynamic Calculation**: Instantly calculates the total investment value based on hardcoded market prices.
- **Data Export**: Includes file handling capabilities to save portfolio summaries to timestamped `.csv` files for external analysis.
- **Robust Error Handling**: Validates user inputs (e.g., negative quantities, unknown tickers, non-numeric inputs) to prevent crashes.

## Problem Statement
The goal was to build a simple stock tracker that:
- Accepts user input for stock names and quantities.
- Uses a hardcoded dictionary to define stock prices.
- Displays the total investment value.
- Provides an option to save the result to a file.

## How to Run
1. Ensure you have Python 3.x installed.
2. Navigate to the project directory: `CodeAlpha_Stock_Portfolio_Tracker`.
3. Run the main script:
   ```bash
   python main.py
   ```
4. Follow the on-screen menu prompts to add stocks and view your portfolio.

## Key Concepts Used
- **Dictionaries**: To store predefined stock prices and manage the user's portfolio.
- **Control Flow**: Using `while` loops for the continuous interactive menu and `if-else` blocks for menu logic.
- **File Handling**: Using Python's built-in `csv` module to generate timestamped reports.
- **Mathematical Operations**: Basic arithmetic for calculating total values (Quantity * Price) and summing them up.

---
Created as part of the CodeAlpha Internship Program.
