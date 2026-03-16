def analyze_password(password,
                     min_length,
                     require_digit = True,
                     require_upper = True,
                     require_symbol = False,
                     banned_words = None):

    SPECIAL_SYMBOLS = "!@#$%^&*()-_=+[]{};:,.?"

    has_special_symbols = False
    for char in password:
        if char in SPECIAL_SYMBOLS:
            has_special_symbols = True
            break
    print(has_special_symbols)

    has_upper = False
    for char in password:
        if char.isupper():
            has_upper = True
            break
    print(has_upper)

    for char in password:
        if char not in banned_words:
            return None

    is_strong = False
    if has_special_symbols and has_upper and banned_words None:

