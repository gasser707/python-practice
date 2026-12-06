"""
Top K words

Write top_words(text, k) that returns the k most common words in text,
as a list of (word, count) tuples.

Rules:
- Words are separated by whitespace.
- Case doesn't matter: "The" and "the" are the same word. Return words lowercase.
- Strip these punctuation characters from the start and end of each word: . , ! ? ; : " '
  (an apostrophe inside a word stays: "don't" is one word)
- Skip anything that is empty after stripping (e.g. "...").
- Order: highest count first; equal counts in alphabetical order.
- If there are fewer than k distinct words, return all of them.

Target: O(n log n) or better.
"""


from collections import Counter


def top_words(text: str, k: int) -> list[tuple[str, int]]:
    words = text.split()
    cleaned_words = [clean_word for w in words if (clean_word := w.strip(" .,!?;:\"'").lower())]
    counter = {}
    for w in cleaned_words:
        counter[w]= counter.get(w, 0) + 1
    counted_word_pairs = [(w, c) for w, c in counter.items()]
    return sorted(counted_word_pairs, key= lambda p: (-p[1], p[0] ))[:k]









if __name__ == "__main__":  
    tests = [
        (("the cat and the hat", 2), [("the", 2), ("and", 1)]),
        (("Hello, hello! HELLO?", 1), [("hello", 3)]),
        (("b a c b a", 5), [("a", 2), ("b", 2), ("c", 1)]),
        (("I don't know, I don't care.", 2), [("don't", 2), ("i", 2)]),
        (("... wow ...", 3), [("wow", 1)]),
        (("", 3), []),
        (("x y z", 0), []),
    ]
    for (text, k), expected in tests:
        got = top_words(text, k)
        status = "ok  " if got == expected else "FAIL"
        print(f"{status} top_words({text!r}, {k}) -> {got}" + ("" if got == expected else f", expected {expected}"))
