from working import convert

def test_valid_times():
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9 AM to 5:00 PM") == "09:00 to 17:00"
    assert convert("10 AM to 8:50 PM") == "10:00 to 20:50"
    assert convert("10:30 PM to 8 AM") == "22:30 to 08:00"

def test_invalid_times():
    try:
        convert("9:60 AM to 5:60 PM")
    except ValueError:
        pass  # Expected ValueError due to invalid minutes
    else:
        assert False, "Expected ValueError"

    try:
        convert("9 AM - 5 PM")
    except ValueError:
        pass  # Expected ValueError due to invalid format
    else:
        assert False, "Expected ValueError"

    try:
        convert("09:00 AM - 17:00 PM")
    except ValueError:
        pass  # Expected ValueError due to invalid PM format
    else:
        assert False, "Expected ValueError"

def test_edge_cases():
    assert convert("12:00 AM to 12:00 PM") == "00:00 to 12:00"
    assert convert("12:00 PM to 12:00 AM") == "12:00 to 00:00"
