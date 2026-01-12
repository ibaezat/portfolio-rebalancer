from dataclasses import dataclass
from typing import Dict

class PortfolioError(Exception):
    """Base exception for errors related to portfolio operations"""
    pass

class InvalidAllocationError(PortfolioError):
    """Exception raised when target allocation is not valid"""
    pass

@dataclass
class Stock:
    """
    Represents a stock in the portfolio
    
    Attributes:
        symbol (str): The stock symbol like 'AAPL' or 'GOOGL'
        quantity (float): The number of shares in the portfolio (can be fractional)
        price (float): The current share price of the stock
    """

    symbol: str
    quantity: float
    price: float

    @property
    def market_value(self) -> float:
        """
        market_value return the current market value of the stock holding
        """

        return self.quantity * self.price

class Portfolio:
    """
    Represents a portfolio of stocks
    it has its current holdings and its target allocations
    
    Portfolio class can compute which stocks to buy or sell to rebalance the portfolio
    according to the target allocation

    Attributes:
        stocks (Dict[str, Stock]): The dictionary mapping stock symbols to Stock objects
    """

    def __init__(self, stocks: Dict[str, Stock], target_allocation: Dict[str, float]):
        """
        __init__ initializes the Portfolio with current stocks and target allocation
        
        Args:
            stocks (Dict[str, Stock]): Current stock holdings
            target_allocation (Dict[str, float]): Target allocation percentages for each stock
        """

        self.stocks = stocks
        self.target_allocation = target_allocation
        self._validate_allocation()
    
    def _validate_allocation(self) -> None:
        """
        _validate_allocation checks if the target allocation sums to 100%
        
        Raises:
            InvalidAllocationError: If the sum of target allocations is not 100%
        """

        total = sum(self.target_allocation.values())

        # if the total is not exactly 100, I consider it invalid so raise an error
        if abs(total - 100.0) > 1e-6:
            raise InvalidAllocationError(f"Target allocation must sum to 100%, but sums to {total}%")
        
        # and if there are stocks in the portfolio not present in the target allocation
        # also I consider it invalid, and raise an error
        missing_stocks = set(self.stocks.keys()) - set(self.target_allocation.keys())
        if missing_stocks:
            raise InvalidAllocationError(f"Stocks missing in target allocation: {missing_stocks}")

    def total_portfolio_value(self) -> float:
        """
        total_portfolio_value computes the total market value of the portfolio
        
        Returns:
            float: Total market value of all stocks in the portfolio
        """

        return sum(stock.market_value for stock in self.stocks.values())
    
    def rebalance(self) -> Dict[str, Dict[str, float]]:
        """
        rebalance computes the buy/sell actions needed to achieve the target allocation
        
        Returns:
            Dict[str, Dict[str, float]]: A dictionary with two keys -> BUY and SELL
            Both keys contains a dictionary mapping stock symbols to quantity to buy/sell
        """

        total_portfolio_value = self.total_portfolio_value()
        actions_to_perform = {'BUY': {}, 'SELL': {}}

        # For each stock, calculate the difference between current and target allocation
        for symbol, stock in self.stocks.items():

            # Get target percentage and value
            target_percentage = self.target_allocation[symbol] / 100.0
            target_value = total_portfolio_value * target_percentage

            # Get current market value that is already served
            current_value = stock.market_value

            # Calculate the difference in value
            diff_in_value = target_value - current_value

            # Calculate the difference in number of stocks
            diff_in_stocks = diff_in_value / stock.price

            if abs(diff_in_stocks) < 1e-6:
                # This is to ignore very small differences
                continue

            if diff_in_stocks > 0:
                # It means we need to buy more stocks
                actions_to_perform['BUY'][symbol] = round(diff_in_stocks, 6)
            else:
                # It means we need to sell some stocks
                actions_to_perform['SELL'][symbol] = round(abs(diff_in_stocks), 6)
        
        return actions_to_perform