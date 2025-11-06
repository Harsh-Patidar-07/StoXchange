# Stock Exchange Simulator

A Python-based real-time stock market simulator with automated trading capabilities and visual price tracking.

## Introduction

This project implements a simulated stock exchange environment with real-time price updates, automated trading algorithms, and interactive visualization. It features:

- Real-time price simulation with configurable volatility
- Live graphical visualization of price movements
- Profit and Loss (P&L) tracking system
- Automated trading algorithm support
- Configurable trading parameters

## Requirements

- Python 3.x
- NumPy
- Matplotlib

Install the required packages using:
```bash
pip install numpy matplotlib
```

## Project Structure

```
Stock_Exchange/
│
├── stock_exchange.py   # Core simulation engine
├── algorithm.py        # Trading algorithm implementation
└── README.md          # Project documentation
```

## Features

### Stock Exchange Simulator (`stock_exchange.py`)

- Real-time price simulation with random walks
- Visual price chart with matplotlib
- Comprehensive P&L tracking:
  - Realized P&L from completed trades
  - Unrealized P&L from current positions
  - Total investment tracking
- Trading functions:
  - Buy stocks with specified quantity
  - Sell stocks with P&L calculation
  - Position tracking

### Trading Algorithm (`algorithm.py`)

- Trend detection system
- Automated buy/sell decision making
- Configurable parameters:
  - Profit targets
  - Stop loss levels
  - Trading frequency
  - Position sizing

## Usage

### Basic Usage

1. Start the simulator with default settings:
```python
from stock_exchange import stock_exchange

# Initialize the exchange
exchange = stock_exchange()

# Run the simulation
while True:
    exchange.simulate()
```

2. Configure custom parameters:
```python
exchange = stock_exchange(
    start_price=500,        # Initial stock price
    magnitude_freq=(1, 5),  # Price movement range
    interval=1,             # Update interval in seconds
    max_points=100         # Maximum points on price chart
)
```

### Trading Operations

Manual trading:
```python
# Buy stocks
exchange.buy(quantity=5)

# Sell stocks
exchange.sell(quantity=3)

# Check P&L
exchange.print_p_and_l()
```

### Running the Automated Trading Algorithm

```python
from algorithm import TradingStrategy
from stock_exchange import stock_exchange

# Initialize
exchange = stock_exchange()
strategy = TradingStrategy()

# Run automated trading
while True:
    exchange.simulate()
    # Algorithm will automatically make trading decisions
```

## Configuration Parameters

### Stock Exchange Parameters

- `start_price`: Initial stock price (default: 500)
- `magnitude_freq`: Tuple of (min, max) price movement range
- `interval`: Time between price updates in seconds
- `exchange_delay`: Delay between trades
- `max_points`: Maximum number of points shown on the price chart

### Trading Strategy Parameters

- `min_profit`: Minimum profit target for selling
- `max_loss`: Maximum loss tolerance (stop loss)
- `trend_length`: Number of periods for trend detection

## Trading Algorithm Logic

The automated trading algorithm uses:
1. Trend detection based on recent price movements
2. Profit target and stop loss mechanisms
3. Position sizing based on market conditions
4. Real-time trade execution

## Performance Tracking

The simulator provides real-time updates of:
- Current stock price
- Holdings quantity
- Total investment amount
- Realized P&L
- Unrealized P&L
- Total P&L

## Limitations

- Simulated environment with simplified market mechanics
- No order book or market depth
- No transaction costs or slippage
- Limited to single stock trading

## Future Improvements

Potential areas for enhancement:
1. Multiple stock trading support
2. Advanced order types (limit, stop)
3. Transaction costs and fees
4. Market depth simulation
5. More sophisticated trading algorithms
6. Historical data import/export
7. Performance analytics and reporting

## License

This project is open-source and available under the MIT License.