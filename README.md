# Portfolio Rebalancer - Task for Fintual

This project implements a simple portfolio management module that is capable of rebalancing a financial portfolio,
this module is part of a personal investments and trading application.

The goal of this project is apply for a position in Fintual's development team,
but talking about technical details, the goal of this portfolio management module is
determine which stocks should be bought or sold in order to rebalance the portfolio according to the target allocation

---

## Approach

The solution focuses on the core functionality and logic:
- Modeling the portfolio and its stocks holdings
- Defining a target allocation for the portfolio by percentages
- Implementing the rebalancing algorithm that computes the but/sell actions required
- Writing unit tests to ensure the correctness of the rebalancing logic
- Providing clear documentation and comments for usage and understanding
- Using Python as the programming language for its simplicity and readability

Rebalancing (rebalance method) is done based on the market value, because
it reflects how real investment portfolios are typically managed

---

## Assumptions and Decisions

I think the problem statement is intentionally ambiguous to allow for different interpretations and solutions...
so the following assumptions and decisions were made:

- Target allocation percentages must sum to **100%**
- Rebalancing is calculated using market value, not number of shares
- Fractional shares are allowed for simplicity
- No transaction fees, taxes, or other costs are considered
- The portfolio can contain any number of stocks
- All stocks in the portfolio must be included in the target allocation

If some of these assumptions are violated, the code raises the appropriate exceptions

---

## UI

I intentionally excluded any user interface, to focus on the core functionality and logic of the rebalancing algorithm

The goal was to keep the scope on functionality, clarity, and testability of the portfolio rebalancing module
However, a UI or API could be added using the existing logic without changes to the core rebalancing functionality

---

## Testing

The project includes unit tests using pytest that cover some scenarios:
- A portfolio that is already balanced
- A portfolio that needs rebalancing, requiring both buy and sell actions
- A portfolio that is created with invalid target allocation percentages
- A portfolio that contains stocks not included in the target allocation

To run the tests, use the following command (you need to have pytest installed):

```bash
python -m pytest
```

---

## Running the project

Install dependencies:

```bash
pip install -r requirements.txt
```