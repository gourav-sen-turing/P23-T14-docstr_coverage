"""Demo module for property decorator support."""


class Temperature:
    """Temperature class with property decorators."""

    def __init__(self, celsius=0):
        """Initialize with temperature in Celsius."""
        self._celsius = celsius

    @property
    def celsius(self):
        """Get temperature in Celsius."""
        return self._celsius

    @celsius.setter
    def celsius(self, value):
        # No docstring - should be caught
        if value < -273.15:
            raise ValueError("Temperature below absolute zero is not possible")
        self._celsius = value

    @celsius.deleter
    def celsius(self):
        # No docstring - should be caught
        self._celsius = None

    @property
    def fahrenheit(self):
        # No docstring - should be caught
        return self._celsius * 9/5 + 32

    @fahrenheit.setter
    def fahrenheit(self, value):
        """Set temperature in Fahrenheit."""
        self._celsius = (value - 32) * 5/9

    def regular_method(self):
        """A regular method with docstring."""
        pass

    def undocumented_method(self):
        # No docstring - should be caught
        pass
