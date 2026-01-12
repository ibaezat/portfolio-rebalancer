import pytest

from portfolio import Portfolio, Stock, InvalidAllocationError

def test_rebalance_function_when_portfolio_is_already_balanced():
    """
    This test is to verify that when the portfolio is already balanced
    according to the target allocation, no buy or sell actions are suggested.

    When: A portfolio is created with stocks that match the target allocation
    Then: The rebalance method should return no actions to perform
    """

    # Having a portfolio with two stocks already balanced
    stocks = {
        'VOO': Stock(symbol='VOO', quantity=10, price=100), # value = 1000
        'TTWO': Stock(symbol='TTWO', quantity=5, price=200) # value = 1000
    }

    target_allocation = {
        'VOO': 50.0,
        'TTWO': 50.0
    }

    # When rebalancing the portfolio
    portfolio = Portfolio(stocks, target_allocation)
    actions = portfolio.rebalance()

    # Then no actions should be suggested

    # no actions to buy
    assert actions["BUY"] == {}
    # no actions to sell
    assert actions["SELL"] == {}

def test_rebelance_function_when_portfolio_needs_rebalancing():
    """
    This test is to verify that when the portfolio is not balanced
    according to the target allocation, the correct buy and sell actions are suggested

    When: A portfolio is created with stocks that do not match the target allocation
    Then: The rebalance method should return the correct actions to perform
    """

    # Having a portfolio with two stocks not balanced
    stocks = {
        'VEU': Stock(symbol='VEU', quantity=5, price=100), # value = 500
        'VGT': Stock(symbol='VGT', quantity=10, price=100) # value = 1000
    }
    # total value = 1500

    target_allocation = {
        'VEU': 50.0, # should be 750
        'VGT': 50.0 # should be 750
    }

    # When rebalancing the portfolio
    portfolio = Portfolio(stocks, target_allocation)
    actions = portfolio.rebalance()

    # Then the correct actions should be suggested

    # VEU needs to buy 2.5 shares
    # VGT needs to sell 2.5 shares
    assert actions["BUY"]["VEU"] == pytest.approx(2.5)
    assert actions["SELL"]["VGT"] == pytest.approx(2.5)

def test_portfolio_creation_when_portfolio_is_created_with_invalid_allocation():
    """
    This test is to verify that when the portfolio is created with an invalid target allocation
    an InvalidAllocationError is raised

    When: A portfolio is created with a target allocation that does not sum to 100%
    Then: An InvalidAllocationError is raised
    """

    # Having a portfolio with two stocks
    stocks = {
        'ASML': Stock(symbol='ASML', quantity=10, price=150),
        'NVDA': Stock(symbol='NVDA', quantity=5, price=200)
    }

    # And an invalid target allocation that sums to 90%
    target_allocation = {
        'ASML': 40.0,
        'NVDA': 50.0
    }

    # When creating the portfolio
    # Then an InvalidAllocationError is raised
    with pytest.raises(InvalidAllocationError) as exc_info:
        Portfolio(stocks, target_allocation)
    
    # And the error message indicates the allocation sum issue
    assert "Target allocation must sum to 100%" in str(exc_info.value)

def test_portfolio_creation_when_portfolio_is_created_with_missing_stock_in_allocation():
    """
    This test is to verify that when the portfolio is created with a target allocation
    missing a stock present in the portfolio, an InvalidAllocationError is raised

    When: A portfolio is created with a target allocation missing a stock
    Then: An InvalidAllocationError is raised
    """

    # Having a portfolio with two stocks
    stocks = {
        'BOTZ': Stock(symbol='BOTZ', quantity=10, price=150),
        'GOOG': Stock(symbol='GOOG', quantity=5, price=200)
    }

    # And a target allocation missing GOOG
    target_allocation = {
        'BOTZ': 100.0
    }

    # When creating the portfolio
    # Then an InvalidAllocationError is raised
    with pytest.raises(InvalidAllocationError) as exc_info:
        Portfolio(stocks, target_allocation)
    
    # and the error message indicates the missing stock issue
    assert "Stocks missing in target allocation" in str(exc_info.value)