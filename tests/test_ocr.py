def test_confidence_filter():
    sample = [
        {"token": "Hello", "confidence": 90},
        {"token": "??", "confidence": 10}
    ]
    filtered = [x for x in sample if x["confidence"] >= 50]
    assert len(filtered) == 1
