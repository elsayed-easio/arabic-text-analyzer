"""محلل النصوص العربية - Arabic Text Analyzer

أداة بسيطة لتحليل النصوص العربية: عدّ الكلمات والجمل والحروف،
إزالة التشكيل، وإيجاد أكثر الكلمات تكرارًا.
"""
import re
import sys
from collections import Counter

DIACRITICS = re.compile(r"[ً-ْـ]")
WORD_RE = re.compile(r"[ء-ي]+")
SENTENCE_SPLIT = re.compile(r"[.!?؟،؛\n]+")

STOP_WORDS = {
    "في", "من", "على", "إلى", "الى", "عن", "أن", "ان", "إن", "هذا", "هذه",
    "ذلك", "تلك", "التي", "الذي", "هو", "هي", "ما", "لا", "كان", "مع",
    "كل", "قد", "أو", "او", "و", "ثم", "لم", "لن", "هل", "بعد", "قبل",
}


def remove_diacritics(text: str) -> str:
    """يحذف التشكيل والتطويل من النص."""
    return DIACRITICS.sub("", text)


def get_words(text: str) -> list[str]:
    """يرجع قائمة الكلمات العربية بعد إزالة التشكيل."""
    return WORD_RE.findall(remove_diacritics(text))


def analyze(text: str, top_n: int = 5) -> dict:
    """يحلل النص ويرجع إحصائيات عنه."""
    words = get_words(text)
    sentences = [s for s in SENTENCE_SPLIT.split(text) if s.strip()]
    meaningful = [w for w in words if w not in STOP_WORDS]
    return {
        "words": len(words),
        "unique_words": len(set(words)),
        "sentences": len(sentences),
        "letters": sum(len(w) for w in words),
        "top_words": Counter(meaningful).most_common(top_n),
    }


def main() -> None:
    text = " ".join(sys.argv[1:]) or sys.stdin.read()
    result = analyze(text)
    print(f"عدد الكلمات: {result['words']}")
    print(f"الكلمات المختلفة: {result['unique_words']}")
    print(f"عدد الجمل: {result['sentences']}")
    print(f"عدد الحروف: {result['letters']}")
    print("أكثر الكلمات تكرارًا:")
    for word, count in result["top_words"]:
        print(f"  {word}: {count}")


if __name__ == "__main__":
    main()
