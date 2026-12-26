class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        cache = {}
        def dfs(i):
            if i == len(s):
                return True
            if i in cache:
                return cache[i]

            for word in wordDict:
                wlen = len(word)
                if s[i: i + wlen] == word:
                    if dfs(i + wlen): 
                        cache[i + wlen] = True
                        return cache[i + wlen]
            cache[i] = False
            return cache[i]

        return dfs(0)
            