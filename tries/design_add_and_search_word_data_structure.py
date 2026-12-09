from __future__ import annotations


# neetcode implementation
class Trie:
    def __init__(self):
        self.children = {}
        # keep whether it's an end of the word
        self.word = False


class WordDictionary:
    def __init__(self):
        # we initialize root as Trie
        self.tree = Trie()

    def addWord(self, word: str) -> None:
        cur = self.tree
        for c in word:
            if c not in cur.children:
                cur.children[c] = Trie()
            cur = cur.children[c]

        cur.word = True

    def search(self, word: str) -> bool:

        def dfs(j, root):
            cur = root
            for i in range(j, len(word)):
                c = word[i]
                if c in cur.children:
                    cur = cur.children[c]
                elif c == '.':
                    return any(dfs(i + 1, root) for root in cur.children.values())
                else:
                    return False

            return cur.word

        return dfs(0, self.tree)


# my implementation (faster)
class WordDictionary_:

    def __init__(self):
        self.words = set()
        self.tree = {}

    def addWord(self, word: str) -> None:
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
        return self.dfs(word, 0, '', self.tree)

    def dfs(self, word: str, idx: int, prefix: str, step: dict) -> bool:
        # '.' can match any character
        n = len(word)
        while idx < n:
            if word[idx] == '.':
                for k in step:
                    if self.dfs(word, idx+1, prefix+k, step[k]):
                        return True
                return False
            elif word[idx] in step:
                prefix += word[idx]
                step = step[word[idx]]
                idx += 1
            else:
                break

        return idx >= n and prefix in self.words


s = WordDictionary()
print(s.addWord('a'))
print(s.search('a'))
print(s.addWord('bb'))
print(s.search('..'))

