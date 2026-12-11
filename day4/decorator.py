# A decorator is a function that takes another function, adds extra behavior,
# and returns a function (usually a wrapper).


def announce(func):
    """Decorator that prints messages before and after a function runs."""

    def wrapper():
        print("Starting...")
        func()
        print("Finished.")

    return wrapper


@announce
def greet():
    print("Hello!")


# This is equivalent to: greet = announce(greet)
greet()
