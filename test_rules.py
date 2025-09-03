from src.rules import tag_email

def test_login_priority():
    cat, pr = tag_email("Urgent: cannot log in", "I'm blocked from accessing my account")
    assert cat == "Login/Access"
    assert pr == "High"

def test_billing_normal():
    cat, pr = tag_email("Billing error on invoice #123", "Please advise")
    assert cat == "Billing"
    assert pr in ("High", "Normal")  # may or may not be urgent

def test_other():
    cat, pr = tag_email("Just saying hi", "No real issue here")
    assert cat == "Other"
