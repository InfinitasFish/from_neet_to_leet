from __future__ import annotations


class PrefixTree:

    def __init__(self):
        self.words = set()
        self.tree = {}

    def insert(self, word: str) -> None:
        self.words.add(word)
        idx = 0
        step = self.tree
        while idx < len(word) and word[idx] in step:
            step = step[word[idx]]
            idx += 1

        while idx < len(word):
            step[word[idx]] = {}
            step = step[word[idx]]
            idx += 1

    def search(self, word: str) -> bool:
        return word in self.words

    def startsWith(self, prefix: str) -> bool:
        idx = 0
        step = self.tree
        while idx < len(prefix) and prefix[idx] in step:
            step = step[prefix[idx]]
            idx += 1

        if idx >= len(prefix):
            return True
        return False


s = PrefixTree()
s.insert("dog")
s.search("dog")
s.search("do")
s.startsWith("do")
s.insert("do")
s.search("do")
