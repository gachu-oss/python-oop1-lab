#!/usr/bin/env python3
"""Book model for the bookstore lab."""


class Book:
    """Represents a book with a title and validated integer page count."""

    def __init__(self, title, page_count):
        # Store title directly and route page_count through the property setter for validation.
        self.title = title
        self.page_count = page_count

    @property
    def page_count(self):
        """Return the book's page count."""
        return self._page_count

    @page_count.setter
    def page_count(self, value):
        # Reject booleans explicitly because bool is a subclass of int in Python.
        if isinstance(value, int) and not isinstance(value, bool):
            self._page_count = value
        else:
            print("page_count must be an integer")

    def turn_page(self):
        """Print a message when turning a page."""
        print("Flipping the page...wow, you read fast!")
