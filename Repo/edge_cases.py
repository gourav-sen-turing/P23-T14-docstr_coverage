"""Edge cases for property decorator detection."""

# Import property from builtins
from builtins import property as prop


class EdgeCases:
    """Class with various property decorator patterns."""

    def __init__(self):
        """Initialize edge cases."""
        self._value = None

    # Standard property
    @property
    def standard(self):
        """Standard property with docstring."""
        return self._value

    # Property using aliased import (should still work)
    @prop
    def aliased(self):
        """Property using aliased decorator."""
        return self._value

    # Chained decorators
    @property
    @classmethod
    def chained(cls):
        """Property with chained decorators."""
        return "class property"

    # Property with complex setter name
    @standard.setter
    def standard(self, value):
        # No docstring - should be caught when --include-setter
        self._value = value

    # Property with complex deleter
    @standard.deleter
    def standard(self):
        # No docstring - should be caught when --include-deleter
        del self._value

    # Regular method that happens to be named 'property'
    def property(self):
        """This is not a property decorator, just a method named property."""
        return "I'm a regular method"

    # Method with no decorators
    def regular_method(self):
        # No docstring - should always be caught
        pass

    # Static method (not property-related)
    @staticmethod
    def static_method():
        """Static method with docstring."""
        return "static"

    # Class method (not property-related)
    @classmethod
    def class_method(cls):
        # No docstring - should be caught
        return cls


# Function outside class (not affected by property decorators)
def standalone_function():
    # No docstring - should be caught
    pass


@property
def weird_module_level():
    """This shouldn't typically happen but let's test it."""
    return "module level property?"
