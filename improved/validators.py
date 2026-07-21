# validators.py
"""Data validation utilities."""

def validate_data_not_empty(data, data_name="data"):
    """Validate data is not empty."""
    if len(data) == 0:
        raise ValueError(f"{data_name} cannot be empty")
    return True

def validate_length_equal(list1, list2, name1="list1", name2="list2"):
    """Validate two lists have equal length."""
    if len(list1) != len(list2):
        raise ValueError(f"{name1} and {name2} must have the same length")
    return True

def validate_positive_sum(values, name="values"):
    """Validate that values sum to a positive number."""
    if round(sum(values), 2) <= 0:
        raise ValueError(f"{name} must sum to a positive number")
    return True