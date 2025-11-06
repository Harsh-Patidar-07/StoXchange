from time import sleep
import random
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

# stock exchange class
class stock_exchange() :
    def __init__(self, 
                start_price = 500,
                magnitude_freq = (1, 5), 
                interval = 1, 
                exchange_delay = 0.05,
                max_points = 100  # Maximum number of points to display
                ) :
        self.start_price = start_price
        self.magnitude_freq = magnitude_freq
        self.interval = interval
        self.exchange_delay = exchange_delay
        self.max_points = max_points

        self.current_rate = start_price
        
        # Initialize price history
        self.price_history = [start_price]
        self.time_points = [0]
        self.current_time = 0
        
        # Set up the plot
        plt.ion()  # Enable interactive mode
        self.fig, self.ax = plt.subplots()
        self.line, = self.ax.plot(self.time_points, self.price_history)
        self.ax.set_title('Real-time Stock Price')
        self.ax.set_xlabel('Time')
        self.ax.set_ylabel('Price')
        plt.grid(True)

        # balance
        self.stock_holding = 0
        self.total_investment = 0  # Track total money invested
        self.realized_pnl = 0      # Track realized profit/loss from sells
        self.p_and_l = 0

    # buy and sell
    def buy(self, quantity):
        # Calculate the cost of this purchase
        purchase_cost = quantity * self.current_rate
        self.total_investment += purchase_cost
        self.stock_holding += quantity
        
    def sell(self, quantity):
        if self.stock_holding >= quantity:
            # Calculate the revenue from this sale
            sale_revenue = quantity * self.current_rate
            # Calculate the average cost per share
            if self.stock_holding > 0:
                avg_cost_per_share = self.total_investment / self.stock_holding
                # Update realized P&L
                self.realized_pnl += sale_revenue - (quantity * avg_cost_per_share)
            # Update total investment proportionally
            self.total_investment = (self.stock_holding - quantity) * avg_cost_per_share
            self.stock_holding -= quantity
            return True
        else:
            return "Exchange Imbalance, not enough stocks to sell"
        
    # print p&l
    def print_p_and_l(self) :
        print(self.p_and_l)
        
    # Simulation
    def simulate(self) :
        nxt = random.randrange(0, 2) # if 0, then move down, if 1, move up
        add_sub_val = random.randrange(self.magnitude_freq[0], self.magnitude_freq[1])
        if nxt == 0 : # move down
            self.current_rate -= add_sub_val
        if nxt == 1 : # move up
            self.current_rate += add_sub_val
            
        # Update time and price history
        self.current_time += 1
        self.price_history.append(self.current_rate)
        self.time_points.append(self.current_time)
        
        # Keep only the last max_points
        if len(self.price_history) > self.max_points:
            self.price_history = self.price_history[-self.max_points:]
            self.time_points = self.time_points[-self.max_points:]
        
        # Update the plot
        self.line.set_data(self.time_points, self.price_history)
        self.ax.relim()
        self.ax.autoscale_view()
        self.fig.canvas.draw()
        self.fig.canvas.flush_events()
        
        # Calculate unrealized P&L from current holdings
        if self.stock_holding > 0:
            avg_cost_per_share = self.total_investment / self.stock_holding
            unrealized_pnl = (self.current_rate - avg_cost_per_share) * self.stock_holding
        else:
            unrealized_pnl = 0
            
        # Update total P&L (realized + unrealized)
        self.p_and_l = self.realized_pnl + unrealized_pnl
        
        print() 
        print(f"Current rate : {self.current_rate}")
        print(f"Current holdings : {self.stock_holding}")
        print(f"Total investment : ${self.total_investment:.2f}")
        print(f"Realized P&L : ${self.realized_pnl:.2f}")
        print(f"Unrealized P&L : ${unrealized_pnl:.2f}")
        print(f"Total P&L : ${self.p_and_l:.2f}")
        print()
        
        # Add a small delay to make the animation visible
        plt.pause(0.001)