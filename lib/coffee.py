#!/usr/bin/env python3


class Coffee:
    def __init__(self, size, price):
        # Store the coffee size using the property setter
        self.size = size

        # Store the coffee price
        self.price = price

    # Getter: retrieves the coffee size
    @property
    def size(self):
        return self._size

    # Setter: validates the coffee size
    @size.setter
    def size(self, value):
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            print("size must be Small, Medium, or Large")

    # Method that gives a tip
    def tip(self):
        print("This coffee is great, here’s a tip!")
        self.price += 1
    