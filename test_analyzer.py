from analyzer import analyze, remove_diacritics


def test_remove_diacritics():
    assert remove_diacritics("مَرْحَبًا") == "مرحبا"


def test_analyze_counts():
    r = analyze("البرمجة ممتعة. البرمجة مفيدة!")
    assert r["words"] == 4
    assert r["sentences"] == 2
    assert r["top_words"][0] == ("البرمجة", 2)
