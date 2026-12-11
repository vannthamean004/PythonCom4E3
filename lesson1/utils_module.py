def average(values):
    if not values:
        return 0
    return sum(values) / len(values)


def is_even(number):
    return number % 2 == 0


def clamp(value, minimum, maximum):
    return max(minimum, min(value, maximum))
