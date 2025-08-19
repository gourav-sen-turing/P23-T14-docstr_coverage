"""Test file to demonstrate property decorator support."""


class Temperature:
    """A class to manage temperature with property decorators."""

    def __init__(self):
        """Initialize with zero temperature."""
        self._celsius = 0

    @property
    def celsius(self):
        """Get temperature in Celsius."""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        # Setter without docstring
        if value < -273.15:
            raise ValueError("Temperature below absolute zero is not possible")
        self._celsius = value

    @celsius.deleter
    def celsius(self):
        # Deleter without docstring
        self._celsius = 0

    @property
    def fahrenheit(self):
        # Property without docstring
        return self._celsius * 9/5 + 32

    def regular_method(self):
        """A regular method with docstring."""
        pass

    def undocumented_method(self):
        # Regular method without docstring
        pass


def standalone_function():
    """A standalone function with docstring."""
    pass
