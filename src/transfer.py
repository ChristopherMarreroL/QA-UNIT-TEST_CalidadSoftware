def transfer(balance, amount):
    if amount <= 0:
        return "INVALID_AMOUNT"

    if amount > balance:
        return "INSUFFICIENT_FUNDS"

    return "TRANSFER_SUCCESS"
