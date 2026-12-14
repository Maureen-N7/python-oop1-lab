#!/usr/bin/env python


class Book:
    def __init__(self, title, page_count):
        # Store the book's title
        self.title = title

        # Set the page count using the property setter
        self.page_count = page_count

    # Getter: retrieves the page count
    @property
    def page_count(self):
        return self._page_count

    # Setter: checks that page_count is an integer
    @page_count.setter
    def page_count(self, value):
        if isinstance(value, int):
            self._page_count = value
        else:
            print("page_count must be an integer")

    # Method that turns a page
    def turn_page(self):
        print("Flipping the page...wow, you read fast!")

    
    
        