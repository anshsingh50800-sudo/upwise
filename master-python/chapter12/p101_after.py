def total_positive(items):
    """Return the sum of all positive amounts."""
    return sum(amount for _, amount in items if amount > 0)
