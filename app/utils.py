def is_valid_amount(amount):
    """
    Check if the amount entered is valid.
    """
    try:
        amount = float(amount)
        return amount > 0
    except ValueError:
        return False


def format_currency(amount):
    """
    Format amount as currency.
    """
    return f"₹{amount:.2f}"


def clean_text(text):
    """
    Remove leading and trailing spaces.
    """
    return text.strip()