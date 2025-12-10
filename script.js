const API_URL = 'http://localhost:5000/api';

const stockSymbolInput = document.getElementById('stockSymbol');
const searchBtn = document.getElementById('searchBtn');
const loading = document.getElementById('loading');
const errorMessage = document.getElementById('errorMessage');
const stockInfo = document.getElementById('stockInfo');
const toggleHistoryBtn = document.getElementById('toggleHistory');
const historyData = document.getElementById('historyData');

// Check if backend server is running
let isServerRunning = false;

// Check server status on page load
window.addEventListener('load', async () => {
    stockSymbolInput.focus();
    await checkServerStatus();
});

// Search functionality
searchBtn.addEventListener('click', searchStock);
stockSymbolInput.addEventListener('keypress', (e) => {
    if (e.key === 'Enter') searchStock();
});

async function searchStock() {
    const symbol = stockSymbolInput.value.trim().toUpperCase();
    
    if (!symbol) {
        showError('Please enter a stock symbol');
        return;
    }

    // Hide previous results
    hideElements();
    showLoading();

    try {
        // Fetch both current data and history
        const response = await fetch(`${API_URL}/stock-full/${symbol}`);
        
        if (!response.ok) {
            throw new Error(`HTTP error! status: ${response.status}`);
        }
        
        const text = await response.text();
        console.log('Raw response:', text);
        
        if (!text) {
            throw new Error('Empty response from server');
        }
        
        const data = JSON.parse(text);

        hideLoading();

        // Check for errors
        if (data.current && data.current.error) {
            showError(data.current.error);
            return;
        }

        // Display current stock info
        displayStockInfo(data.current);

        // Store history data for toggle
        if (data.history && data.history.history) {
            displayHistory(data.history.history);
        }

        stockInfo.style.display = 'block';

    } catch (error) {
        hideLoading();
        console.error('Full error object:', error);
        console.error('Error message:', error.message);
        
        if (error.message.includes('Failed to fetch') || error.message.includes('ERR_CONNECTION_REFUSED')) {
            showError('❌ Cannot connect to backend server. Make sure to run: python backend.py');
        } else if (error.message.includes('JSON') || error.message.includes('Unexpected token')) {
            showError('❌ Backend returned invalid data. Check server logs for details.');
        } else if (error.message.includes('HTTP error')) {
            showError(`❌ Server error: ${error.message}`);
        } else {
            showError(`Failed to fetch data: ${error.message}`);
        }
    }
}

function displayStockInfo(stock) {
    document.getElementById('symbol').textContent = stock.symbol || '-';
    document.getElementById('name').textContent = stock.name || '-';
    document.getElementById('price').textContent = `$${stock.price || '-'}`;
    
    const change = stock.change || '-';
    const changePercent = stock.changePercent || '-';
    const changeDisplay = change !== '-' ? `${change} (${changePercent}%)` : '-';
    document.getElementById('change').textContent = changeDisplay;
    document.getElementById('changePercent').textContent = `${changePercent}%`;

    // Color code the price based on change
    const priceElement = document.getElementById('price');
    if (stock.change < 0) {
        priceElement.style.color = '#c62828';
    } else if (stock.change > 0) {
        priceElement.style.color = '#2e7d32';
    }
}

function displayHistory(history) {
    const historyBody = document.getElementById('historyBody');
    historyBody.innerHTML = '';

    if (!history || history.length === 0) {
        historyBody.innerHTML = '<tr><td colspan="2" style="text-align: center;">No history data available</td></tr>';
        return;
    }

    history.forEach(day => {
        const row = document.createElement('tr');
        row.innerHTML = `
            <td>${day.date}</td>
            <td>$${day.close.toFixed(2)}</td>
        `;
        historyBody.appendChild(row);
    });
}

// Toggle history visibility
toggleHistoryBtn.addEventListener('click', () => {
    if (historyData.style.display === 'none') {
        historyData.style.display = 'block';
        toggleHistoryBtn.textContent = 'Hide History';
    } else {
        historyData.style.display = 'none';
        toggleHistoryBtn.textContent = 'Show History';
    }
});

function showLoading() {
    loading.style.display = 'block';
}

function hideLoading() {
    loading.style.display = 'none';
}

function showError(message) {
    errorMessage.textContent = message;
    errorMessage.style.display = 'block';
}

function hideError() {
    errorMessage.style.display = 'none';
}

function hideElements() {
    hideError();
    stockInfo.style.display = 'none';
    historyData.style.display = 'none';
    toggleHistoryBtn.textContent = 'Show History';
}

// Check if the backend server is running
async function checkServerStatus() {
    try {
        const response = await fetch(`${API_URL}/stock/test`, { 
            signal: AbortSignal.timeout(3000)
        });
        isServerRunning = true;
    } catch (error) {
        isServerRunning = false;
        showError('⚠️ Backend server is not running. Please start it by running: python backend.py');
    }
}

// Focus input on page load
window.addEventListener('load', () => {
    stockSymbolInput.focus();
});
