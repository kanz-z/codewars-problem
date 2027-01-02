def validate_pin(pin):
    return pin.isnumeric() and (len(pin) == 4 or len(pin) == 6)