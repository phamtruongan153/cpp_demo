def safe_divide(a, b):
    """Chia a cho b. Trả về None khi b bằng 0."""
    if b == 0:
        return None
    return a / b
