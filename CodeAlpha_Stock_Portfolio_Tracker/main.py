from portfolio_tracker import PortfolioTracker

def main():
    """Entry point for the Stock Portfolio Tracker."""
    try:
        tracker = PortfolioTracker()
        tracker.run()
    except KeyboardInterrupt:
        print("\n\nProgram manually terminated. Goodbye!")
    except Exception as e:
        print(f"\nAn unexpected error occurred: {e}")

if __name__ == "__main__":
    main()
