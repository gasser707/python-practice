"""
Group anagrams

Two words are anagrams if they use exactly the same letters, e.g. "eat", "tea", "ate".

Write group_anagrams(words) that groups the words that are anagrams of each other.

Rules:
- Words are lowercase letters only.
- Keep duplicates: ["aa", "aa"] is one group with both.
- Inside each group, words are in alphabetical order.
- Groups are ordered by size (biggest first); groups of equal size are ordered by their first word.

Example:
    group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    -> [["ate", "eat", "tea"], ["nat", "tan"], ["bat"]]

Target: O(n * m log m), where n = number of words and m = length of the longest word.
"""



from collections import defaultdict


def group_anagrams(words: list[str]) -> list[list[str]]:



if __name__ == "__main__":
    tests = [
        (["eat", "tea", "tan", "ate", "nat", "bat"], [["ate", "eat", "tea"], ["nat", "tan"], ["bat"]]),
        (["dog", "ogd", "cat", "act"], [["act", "cat"], ["dog", "ogd"]]),
        (["abc", "cba", "bca", "xyz", "zyx", "q"], [["abc", "bca", "cba"], ["xyz", "zyx"], ["q"]]),
        (["aa", "aa", "a"], [["aa", "aa"], ["a"]]),
        (["listen", "silent", "enlist", "google"], [["enlist", "listen", "silent"], ["google"]]),
        (["a"], [["a"]]),
        ([], []),
    ]
    for words, expected in tests:
        got = group_anagrams(words)
        status = "ok  " if got == expected else "FAIL"
        print(f"{status} group_anagrams({words}) -> {got}" + ("" if got == expected else f", expected {expected}"))
