from text_recognition.lexicon import TrieLexicon

def test_trie_contains():
    lex = TrieLexicon()
    lex.insert("hello")
    assert lex.contains("hello")
    assert not lex.contains("helo")
