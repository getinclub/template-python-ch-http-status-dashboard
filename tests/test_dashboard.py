from src.dashboard import should_alert

def test_alert():
    assert should_alert([500,404,503]) is True
    assert should_alert([200,500,404]) is False
