from text_recognition.rules import make_rules

def test_rules_exist():
    rules = make_rules()
    assert any(r.name == "Number" for r in rules)
