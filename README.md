# 📈 Stock Market Data Viewer - Setup Guide

## Installation & Setup

### Step 1: Install Required Python Packages

Run this command in PowerShell:

```powershell
pip install flask flask-cors requests
```

### Step 2: Start the Backend Server

Run the Flask backend server:

```powershell
python backend.py
```

You should see:
```
🚀 Starting Stock Market API Server...
📌 Server running at http://localhost:5000
```

### Step 3: Open the Frontend

Open `index.html` in your web browser, or navigate to:
```
http://localhost:5000
```

## Features

✅ **Real-time Stock Data** - Get current price, company name, and price changes
✅ **Historical Data** - View the last 10 days of stock price history
✅ **Beautiful UI** - Modern gradient design with smooth animations
✅ **Error Handling** - Clear error messages for invalid symbols or API issues
✅ **Responsive Design** - Works on desktop and mobile devices

## How to Use

1. Enter a stock symbol (e.g., AAPL, GOOGL, TSLA, MSFT)
2. Click "Search Stock" or press Enter
3. View the current stock information
4. Click "Show History" to view the last 10 days of price history

## Project Structure

```
python project/
├── app.py                 # Original CLI application
├── backend.py             # Flask API server (NEW)
├── index.html             # Frontend HTML (NEW)
├── style.css              # Frontend CSS styling (NEW)
├── script.js              # Frontend JavaScript logic (NEW)
└── README.md              # This file
```

## API Endpoints

### Get Current Stock Data
```
GET http://localhost:5000/api/stock/<SYMBOL>
```

Example: `http://localhost:5000/api/stock/AAPL`

### Get Historical Data
```
GET http://localhost:5000/api/history/<SYMBOL>
```

Example: `http://localhost:5000/api/history/AAPL`

### Get Both (Current + History)
```
GET http://localhost:5000/api/stock-full/<SYMBOL>
```

Example: `http://localhost:5000/api/stock-full/AAPL`

## Troubleshooting

### Port 5000 already in use?
Change the port in `backend.py`:
```python
app.run(debug=True, port=5001)  # Use 5001 instead
```
Then update the API_URL in `script.js`:
```javascript
const API_URL = 'http://localhost:5001/api';
```

### CORS Errors?
Make sure `flask_cors` is installed:
```powershell
pip install flask-cors
```

### API Key Invalid?
Your API key in `backend.py` may be invalid. Get a free key from:
https://site.financialmodelingprep.com/

## Data Source

All stock data is provided by **Financial Modeling Prep**:
https://site.financialmodelingprep.com/
