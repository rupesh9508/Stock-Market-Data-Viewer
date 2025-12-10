import requests
import sys
import json

API_KEY = "4D6w4D6wHCcS8zMkAgJG1LwTyLqBDii8YwZy"

class Stock:
    def __init__(self, symbol):
        self.symbol = symbol.upper()
        self.base_url = f"https://site.financialmodelingprep.com/api/v3/quote/{self.symbol}?apikey={API_KEY}"
        self.history_url = f"https://site.financialmodelingprep.com/api/v3/historical-price-full/{self.symbol}?apikey={API_KEY}"

    def get_current_price(self):
        try:
            response = requests.get(self.base_url)
            if response.status_code == 401:
                print("❌ UNAUTHORIZED: Invalid API key. Please check your API key.")
                return None
            if response.status_code == 403:
                print("❌ ACCESS DENIED: Check if API key is valid or free tier limit exceeded.")
                return None

            data = response.json()

            if not data:
                print("❌ No stock data found. Check symbol spelling.")
                return None

            stock = data[0]
            print("\n===============================")
            print(f"📌 Stock Symbol: {self.symbol}")
            print(f"🏢 Company Name: {stock.get('name', 'N/A')}")
            print(f"💰 Current Price: ${stock.get('price', 'N/A')}")
            print(f"📉 Change: {stock.get('change', 'N/A')} (${stock.get('changesPercentage', 'N/A')}%)")
            print("===============================\n")
            return True

        except Exception as e:
            print("⚠ Error:", e)
            return None

    def show_history(self):
        try:
            response = requests.get(self.history_url)
            data = response.json()

            if "historical" not in data:
                print("❌ Historical data not available.")
                return

            history = data["historical"][:10]  # Last 10 entries

            print("\n📊 Price History (Last 10 Days)")
            print("-------------------------------------")
            print("Date\t\tClose Price")
            for day in history:
                print(f"{day['date']}\t${day['close']}")

            print("-------------------------------------\n")

        except Exception as e:
            print("⚠ Error fetching history:", e)


# -------------------------------
# MAIN PROGRAM
# -------------------------------

print("📈 Welcome to Stock Market Data Viewer")

while True:
    symbol = input("Enter stock symbol (or 'quit' to exit): ")

    if symbol.lower() == "quit":
        print("👋 Exiting program. Goodbye!")
        break

    stock = Stock(symbol)

    if stock.get_current_price():
        show = input("Show last 10 days history? (yes/no): ")

        if show.lower() == "yes":
            stock.show_history()
