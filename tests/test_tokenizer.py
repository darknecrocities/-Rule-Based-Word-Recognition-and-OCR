from text_recognition.tokenizer import tokenize

def test_basic_tokenization():
    text = "Hello, world! 2025-01-06"
    tokens = tokenize(text)
    assert "Hello" in tokens
    assert "world" in tokens
