# Moving Average

This project contains a Jupyter notebook that downloads EUR/USD foreign-exchange data and backtests a simple 200-day exponential moving average (EMA) strategy.

## Strategy

- Fetches historical `EURUSD=X` closing prices from Yahoo Finance, starting in 2004.
- Buys when the closing price crosses above the 200-day EMA.
- Sells when the closing price crosses below the 200-day EMA.
- Uses a long-only position: there is at most one position and no leverage.
- Evaluates signals on the close of day `t` and fills them on the close of day `t + 1`, avoiding look-ahead.
- Ignores the first 199 bars as EMA warm-up.
- Applies a configurable round-trip trading cost of 1 EUR/USD pip by default.

The notebook compares the strategy's growth and risk with a buy-and-hold benchmark. Its performance table includes total return, CAGR, annualised volatility, Sharpe ratio, maximum drawdown, trade statistics, profit factor, time in market, and average holding period.

## Requirements

- Python 3
- Jupyter Notebook or JupyterLab
- Internet access for downloading market data

Python packages:

```text
matplotlib
numpy
pandas
yfinance
```

## Setup

Create a virtual environment and install the dependencies:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install jupyter matplotlib numpy pandas yfinance
```

## Usage

From the project directory, start Jupyter:

```powershell
jupyter notebook Moving-average.ipynb
```

Run all cells in order. The notebook will:

1. Download EUR/USD closing prices.
2. Plot the historical closing-price series.
3. Build the 200-day EMA and generate trading signals.
4. Calculate trade and portfolio performance.
5. Plot the EUR/USD price with buy/sell markers and compare strategy growth with buy-and-hold.

You can change `EMA_LEN` or `COST_PIPS` in the strategy cell to experiment with different parameters.

## Project File

- [Moving-average.ipynb](Moving-average.ipynb) - market-data download, backtest implementation, statistics, and charts.


