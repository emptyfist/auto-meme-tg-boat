def human_format(num):
    """
    Format a number into a human-readable string with appropriate suffix (K, M, B, T).
    
    Args:
        num (float): The number to format
        
    Returns:
        str: Formatted number with appropriate suffix (e.g., 1.5K, 2.3M, 1.1B)
    """
    num = float('{:.3g}'.format(num))
    magnitude = 0
    while abs(num) >= 1000:
        magnitude += 1
        num /= 1000.0
    return '{}{}'.format('{:f}'.format(num).rstrip('0').rstrip('.'), ['', 'K', 'M', 'B', 'T'][magnitude])