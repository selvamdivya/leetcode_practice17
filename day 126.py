from collections import defaultdict

class Solution:
    def findLadders(self, beginWord, endWord, wordList):
        words = set(wordList)

        if endWord not in words:
            return []

        parents = defaultdict(list)
        level = {beginWord}

        while level and endWord not in level:
            words -= level
            next_level = set()

            for word in level:
                for i in range(len(word)):
                    for ch in "abcdefghijklmnopqrstuvwxyz":
                        new_word = word[:i] + ch + word[i+1:]

                        if new_word in words:
                            next_level.add(new_word)
                            parents[new_word].append(word)

            level = next_level

        result = []

        def dfs(word, path):
            if word == beginWord:
                result.append(path[::-1])
                return

            for parent in parents[word]:
                dfs(parent, path + [parent])

        dfs(endWord, [endWord])

        return result