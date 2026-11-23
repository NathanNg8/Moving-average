import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import yfinance as yf

# 1. Fetch FX data (e.g., EUR/USD)
pair = "EURUSD=X"
df = yf.download(pair, start="2003-01-01", end="2026-11-01", progress=False)

if df.empty:
    raise RuntimeError(f"No data returned for {pair}")

# Recent yfinance versions can return a MultiIndex column layout.
if isinstance(df.columns, pd.MultiIndex):
    close = df["Close"][pair].copy()
else:
    close = df["Close"].copy()

plt.figure(figsize=(12, 6))
plt.plot(df.index, close)
plt.title(f"{pair} Closing Price")
plt.xlabel("Date")
plt.ylabel("Closing Price")
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

