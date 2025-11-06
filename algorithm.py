from stock_exchange import stock_exchange
from time import sleep
import numpy as np
from collections import deque

class TradingStrategy:
    def __init__(self):
        self.price_history = deque(maxlen=5)  # Only keep last 5 prices
        self.min_profit = 3  # Minimum profit to take
        self.max_loss = -5   # Maximum loss to accept
        self.trend_length = 3  # Number of periods to check for trend
        
    def detect_trend(self, current_price):
        if len(self.price_history) < self.trend_length:
            return "unknown"
        
        # Get the last few prices
        recent_prices = list(self.price_history)[-self.trend_length:]
        
        # Check if price is consistently increasing or decreasing
        is_increasing = all(recent_prices[i] <= recent_prices[i+1] for i in range(len(recent_prices)-1))
        is_decreasing = all(recent_prices[i] >= recent_prices[i+1] for i in range(len(recent_prices)-1))
        
        if is_increasing:
            return "up"
        elif is_decreasing:
            return "down"
        return "sideways"
    
    def should_buy(self, current_price):
        if len(self.price_history) < 3:
            return True  # Buy first position to start trading
        
        trend = self.detect_trend(current_price)
        price_change = current_price - self.price_history[-1]
        
        # Buy if price is dropping (potential bottom) or starting to trend up
        return trend == "down" or (trend == "sideways" and price_change > 0)
    
    def should_sell(self, current_price, entry_price):
        profit = current_price - entry_price
        
        # Sell if we hit our profit target or stop loss
        if profit >= self.min_profit or profit <= self.max_loss:
            return True
            
        # Sell if trend reverses after making some profit
        if profit > 0 and self.detect_trend(current_price) == "down":
            return True
            
        return False
    
    def update_data(self, price):
        self.price_history.append(price)

# Initialize the exchange
exchange = stock_exchange(
    start_price=500,
    magnitude_freq=(1, 5),
    interval=0.5,  # Faster updates
    exchange_delay=0.1
)

# Initialize trading strategy
strategy = TradingStrategy()
last_buy_price = 0
total_trades = 0
profitable_trades = 0

print("Starting trading algorithm...")
print("Using trend-following strategy with profit targets")
print(f"Profit target: {strategy.min_profit} points")
print(f"Stop loss: {strategy.max_loss} points")

while True:
    exchange.simulate()
    strategy.update_data(exchange.current_rate)
    
    # Trading logic
    if exchange.stock_holding == 0:
        if strategy.should_buy(exchange.current_rate):
            print(f"\nBUY: {exchange.current_rate:.2f}")
            exchange.buy(1)  # Always buy 1 share for simplicity
            last_buy_price = exchange.current_rate
            total_trades += 1
            
    elif exchange.stock_holding > 0:
        current_profit = exchange.current_rate - last_buy_price
        print(f"\rHolding - Price: {exchange.current_rate:.2f}, Profit: {current_profit:.2f}", end="")
        
        if strategy.should_sell(exchange.current_rate, last_buy_price):
            print(f"\nSELL: {exchange.current_rate:.2f}")
            print(f"Profit from trade: {current_profit:.2f}")
            
            if current_profit > 0:
                profitable_trades += 1
                
            exchange.sell(exchange.stock_holding)
            
            # Print trading statistics
            win_rate = (profitable_trades / total_trades * 100) if total_trades > 0 else 0
            print(f"Win Rate: {win_rate:.1f}% ({profitable_trades}/{total_trades} trades)")
    
    sleep(exchange.interval)