"""
Operator Overloading with Money

We want to represent money with an amount and a currency

Step 1
Create a class Money(amount, currency)

Step 2
Support addition:
    Money(10, "CAD") + Money(5, "CAD") -> Money(15, "CAD")

Step 3
If currencies differ, raise an error.

Step 4
Add a nice __repr__:
    Money(10, "USD")
"""

class Money:
    def __init__(self, amount, currency):
        self.amount = amount
        self.currency = currency

    def __add__(self, other):
        pass # TO COMPLETE

    def __repr__(self):
        pass # TO COMPLETE