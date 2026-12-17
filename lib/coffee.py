#!/usr/bin/env python3
"""Coffee model for the bookstore lab."""


class Coffee:
    """Represents a coffee drink with a validated size and price."""

    VALID_SIZES = ("Small", "Medium", "Large")

    def __init__(self, size, price):
        # Route size through the property setter for validation and store price.
        self.size = size
        self.price = price

    @property
    def size(self):
        """Return the coffee size."""
        return self._size

    @size.setter
    def size(self, value):
        # Only allow the exact sizes defined by the lab specification.
        if value in self.VALID_SIZES:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    def tip(self):
        """Print a tip message and increase the coffee price by 1."""
        # Matches the right single quotation mark (U+2019) expected by lib/testing/coffee_test.py.
        print("This coffee is great, here’s a tip!")
        self.price += 1
