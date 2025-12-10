import requests
from flask import Flask, jsonify, request
from flask_cors import CORS
import json
from datetime import datetime, timedelta
import random

app = Flask(__name__)
CORS(app)

API_KEY = "4D6wHCcS8zMkAgJG1LwTyLqBDii8YwZy"

# Mock data for demonstration
MOCK_STOCKS = {
    "AAPL": {
        "symbol": "AAPL",
        "name": "Apple Inc.",
        "price": 245.35,
        "change": -2.15,
        "changesPercentage": -0.87
    },
    "GOOGL": {
        "symbol": "GOOGL",
        "name": "Alphabet Inc.",
        "price": 178.50,
        "change": 3.25,
        "changesPercentage": 1.85
    },
    "MSFT": {
        "symbol": "MSFT",
        "name": "Microsoft Corporation",
        "price": 432.80,
        "change": 5.10,
        "changesPercentage": 1.19
    },
    "TSLA": {
        "symbol": "TSLA",
        "name": "Tesla Inc.",
        "price": 315.65,
        "change": -8.45,
        "changesPercentage": -2.61
    },
    "NVDA": {
        "symbol": "NVDA",
        "name": "NVIDIA Corporation",
        "price": 880.20,
        "change": 12.50,
        "changesPercentage": 1.44
    }
}

def generate_mock_history(symbol):
    """Generate mock historical data for the last 10 days"""
    history = []
    base_price = MOCK_STOCKS.get(symbol, {}).get("price", 100)
    
    for i in range(10, 0, -1):
        date = (datetime.now() - timedelta(days=i)).strftime("%Y-%m-%d")
        # Random price variation
        price = base_price + random.uniform(-10, 10)
        history.append({
            "date": date,
            "close": round(price, 2)
        })
    return history

class Stock:
    def __init__(self, symbol):
        self.symbol = symbol.upper()
        self.base_url = f"https://financialmodelingprep.com/api/v3/quote/{self.symbol}?apikey={API_KEY}"
        self.history_url = f"https://financialmodelingprep.com/api/v3/historical-price-full/{self.symbol}?apikey={API_KEY}"

    def get_current_price(self):
        # First try real API
        try:
            response = requests.get(self.base_url, timeout=5)
            print(f"API Response Status: {response.status_code}")
            print(f"API Response Text: {response.text[:200]}")
            
            if response.status_code == 401:
                return {"error": "❌ UNAUTHORIZED: Invalid API key. Please check your API key."}
            if response.status_code == 403:
                return {"error": "❌ ACCESS DENIED: Check if API key is valid or free tier limit exceeded."}
            if response.status_code == 200:
                data = response.json()
                if data:
                    stock = data[0]
                    return {
                        "symbol": self.symbol,
                        "name": stock.get('name', 'N/A'),
                        "price": stock.get('price', 'N/A'),
                        "change": stock.get('change', 'N/A'),
                        "changePercent": stock.get('changesPercentage', 'N/A'),
                        "source": "live"
                    }
        except Exception as e:
            print(f"Real API failed: {str(e)}")
        
        # Fall back to mock data
        print(f"Using mock data for {self.symbol}")
        if self.symbol in MOCK_STOCKS:
            stock_data = MOCK_STOCKS[self.symbol].copy()
            stock_data["source"] = "demo"
            return stock_data
        else:
            return {"error": f"❌ Stock symbol '{self.symbol}' not found in demo data. Try: AAPL, GOOGL, MSFT, TSLA, NVDA"}

    def get_history(self):
        # First try real API
        try:
            response = requests.get(self.history_url, timeout=5)
            print(f"History API Response Status: {response.status_code}")
            
            if response.status_code == 200:
                data = response.json()
                if "historical" in data:
                    history = data["historical"][:10]
                    return {
                        "history": [
                            {
                                "date": day['date'],
                                "close": day['close']
                            }
                            for day in history
                        ],
                        "source": "live"
                    }
        except Exception as e:
            print(f"Real API history failed: {str(e)}")
        
        # Fall back to mock history
        print(f"Using mock history for {self.symbol}")
        if self.symbol in MOCK_STOCKS:
            return {
                "history": generate_mock_history(self.symbol),
                "source": "demo"
            }
        else:
            return {"error": "❌ Historical data not available."}


@app.route('/api/stock/<symbol>', methods=['GET'])
def get_stock_data(symbol):
    """Get current stock price data"""
    stock = Stock(symbol)
    return jsonify(stock.get_current_price())


@app.route('/api/test', methods=['GET'])
def test():
    """Test endpoint to verify server is running"""
    return jsonify({"status": "ok", "message": "Server is running"})


@app.route('/api/history/<symbol>', methods=['GET'])
def get_stock_history(symbol):
    """Get historical stock price data"""
    stock = Stock(symbol)
    return jsonify(stock.get_history())


@app.route('/api/stock-full/<symbol>', methods=['GET'])
def get_full_stock_data(symbol):
    """Get both current price and history"""
    stock = Stock(symbol)
    current = stock.get_current_price()
    history = stock.get_history()
    
    return jsonify({
        "current": current,
        "history": history
    })


@app.route('/api/income-statement/<symbol>', methods=['GET'])
def get_income_statement(symbol):
    """Fetch income statement data from Financial Modeling Prep (stable endpoint)."""
    url = f"https://financialmodelingprep.com/stable/income-statement?symbol={symbol}&apikey={API_KEY}"
    try:
        resp = requests.get(url, timeout=10)
        print(f"Income-statement request for {symbol}: status={resp.status_code}")
        if resp.status_code != 200:
            return jsonify({"error": f"API returned status {resp.status_code}", "status_code": resp.status_code}), resp.status_code

        # Attempt to parse JSON and return it transparently
        try:
            data = resp.json()
            return jsonify({"symbol": symbol.upper(), "income_statement": data})
        except Exception as e:
            print(f"Error parsing income-statement JSON: {e}")
            return jsonify({"error": "Invalid JSON from upstream API", "details": str(e), "raw": resp.text[:1000]}), 502
    except requests.exceptions.RequestException as re:
        print(f"Network error fetching income statement: {re}")
        return jsonify({"error": "Network error contacting upstream API", "details": str(re)}), 502


if __name__ == '__main__':
    print("🚀 Starting Stock Market API Server...")
    print("📌 Server running at http://localhost:5000")
    print("🌐 Frontend available at http://localhost:5000")
    app.run(debug=True, port=5000)
