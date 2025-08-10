import yfinance as yf
import matplotlib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

matplotlib.use("TkAgg")  # Force GUI backend

# Download historical data for Apple over the past year
data = yf.download("AAPL", start="2024-08-01", end="2025-08-01")

ibalance = 1000
balance = ibalance
shares = 0
portfolioVals = []

#SMA - simple moving average average of pices of N days 
#EMA - exponentially moving average like SMA but more weight given to recent data
data["EMA50"] = data["Close"].ewm(span=50, adjust=False).mean()
data["EMA20"] = data["Close"].ewm(span=20, adjust=False).mean() #adjust = False means computationally faster and trades "more like a trader"

data["Signal"] = 0  # default: HOLD
data["Signal"] = np.where(data["EMA20"] > data["EMA50"], 1, data["Signal"])  # BUY   -->        np.where(condition, value_if_true, value_if_false)
data["Signal"] = np.where(data["EMA20"] < data["EMA50"], -1, data["Signal"]) # SELL
data["Position"] = data["Signal"].shift(1)  # avoid lookahead bias


for i in data.index:
    price = data["Close"].loc[i].item()
    sig = data["Position"].loc[i].item()

    print(sig, price)

    if sig == 1 and shares == 0:
        shares = balance/price
        balance = 0
    
    elif sig == -1 and shares > 0:
        balance = shares * price 
        shares = 0
    
    portfolioval = balance + (shares * price)
    portfolioVals.append(portfolioval)

portfolio_series = pd.Series(portfolioVals, index=data.index)

# Print first few rows to see what data looks like
print(data.head())

print(f"Your final portfolio value was {portfolioval}")

buy_signals = data[data['Position'] == 1]
sell_signals = data[data['Position'] == -1]

# Plot
plt.figure(figsize=(14, 7))
plt.plot(data["Close"], label="Close")
plt.plot(data["EMA20"], label="EMA20")
plt.plot(data["EMA50"], label="EMA50")
plt.scatter(buy_signals.index, buy_signals['Close'], marker='^', color='g', label='Buy', s=20)
plt.scatter(sell_signals.index, sell_signals['Close'], marker='v', color='r', label='Sell', s=20)
plt.plot(portfolio_series, label="Portfolio Value")
plt.title("AAPL Price + EMA Strategy")
plt.xlabel("Date")
plt.ylabel("Price ($)")
plt.grid(True)
plt.legend()
plt.show()