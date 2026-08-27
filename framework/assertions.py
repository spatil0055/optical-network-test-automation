def assert_in_range(value, minimum, maximum, metric):
    assert minimum <= value <= maximum, f"{metric}={value} outside [{minimum}, {maximum}]"

def assert_below(value, maximum, metric):
    assert value <= maximum, f"{metric}={value} exceeds {maximum}"
