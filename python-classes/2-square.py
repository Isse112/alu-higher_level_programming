#!/usr/bin/python3
"""Module that defines a square and validates its size."""


class Square:
    """A class that defines a square by its size."""

    def __init__(self, size=0):
        """Initialize a square after checking the type and value of size."""
        if type(size) is not int:
            raise TypeError("size must be an integer")
        if size < 0:
            raise ValueError("size must be >= 0")
        self.__size = size
