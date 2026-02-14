from src.transfer import transfer

def test_transfer_success():
    assert transfer(1000, 200) == "TRANSFER_SUCCESS"

def test_invalid_amount():
    assert transfer(1000, 0) == "INVALID_AMOUNT"

def test_insufficient_funds():
    assert transfer(100, 500) == "INSUFFICIENT_FUNDS"
