"""Edge cases for property decorator detection."""

# Edge case 1: Nested class with properties
class OuterClass:
    """Outer class."""

    class InnerClass:
        """Inner class with properties."""

        @property
        def inner_prop(self):
            """Inner property with docstring."""
            return 42

        @inner_prop.setter
        def inner_prop(self, value):
            pass  # No docstring

    @property
    def outer_prop(self):
        return "outer"  # No docstring


# Edge case 2: Multiple properties with same name pattern
class MultiProperty:
    """Class with multiple properties."""

    @property
    def value(self):
        """First property."""
        return self._value1

    @property
    def value2(self):
        """Second property."""
        return self._value2

    @value.setter
    def value(self, val):
        self._value1 = val  # No docstring

    @value2.setter
    def value2(self, val):
        """Documented setter."""
        self._value2 = val


# Edge case 3: Property with only getter (no setter/deleter)
class ReadOnlyProperty:
    """Class with read-only property."""

    @property
    def readonly(self):
        """Read-only property."""
        return "constant"


# Edge case 4: Property decorator from different import styles
from builtins import property as prop

class CustomProperty:
    """Class using aliased property decorator."""

    # Note: This won't be detected as property since we check for exact 'property' name
    @prop
    def custom(self):
        return "custom"  # No docstring


# Edge case 5: Method that looks like property but isn't
class FakeProperty:
    """Class with methods that might be confused with properties."""

    def setter(self):
        """Not actually a setter."""
        pass

    def deleter(self):
        """Not actually a deleter."""
        pass

    def property(self):
        """Method named property but not a decorator."""
        pass
