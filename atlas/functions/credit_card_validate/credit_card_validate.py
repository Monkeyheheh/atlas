def credit_card_validate(card_number):
    """Validate credit card using Luhn algorithm."""
    card_number = ''.join(filter(str.isdigit, card_number))
    if len(card_number) < 13 or len(card_number) > 19:
        return False
    
    total = 0
    reverse_digits = card_number[::-1]
    
    for i, digit in enumerate(reverse_digits):
        n = int(digit)
        if i % 2 == 1:
            n *= 2
            if n > 9:
                n = n // 10 + n % 10
        total += n
    
    return total % 10 == 0