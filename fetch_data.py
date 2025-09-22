import yfinance as yf
import pandas as pd

def fetch_stock_data():
    ticker = input("Enter the stock ticker symbol (e.g., AAPL): ").upper()
    start_date = input("Enter start date (YYYY-MM-DD): ")
    end_date = input("Enter end date (YYYY-MM-DD): ")

    try:
        print(f"\nFetching data for {ticker} from {start_date} to {end_date}...\n")
        data = yf.download(ticker, start=start_date, end=end_date)

        if data.empty:
            print("No data found. Please check the ticker or date range.")
            return

        # Save to CSV
        filename = f"{ticker}_data.csv"
        data.to_csv(filename)
        print(f"Data saved to {filename}")
        print(data.head())

    except Exception as e:
        print("Something went wrong:", e)

if __name__ == "__main__":
    fetch_stock_data()
