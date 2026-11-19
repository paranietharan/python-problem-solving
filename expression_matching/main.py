class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        # previous[j] matches the consumed text against the first j pattern characters.
        previous = [False] * (len(p) + 1)
        previous[0] = True
        for j in range(2, len(previous)):
            if p[j - 1] == "*":
                previous[j] = previous[j - 2]

        for char in s:
            current = [False] * len(previous)
            for j, token in enumerate(p, start=1):
                if token == "*" and j >= 2:
                    current[j] = current[j - 2] or (previous[j] and p[j - 2] in (char, "."))
                elif token in (char, "."):
                    current[j] = previous[j - 1]
            previous = current
        return previous[-1]


if __name__ == "__main__":
    solution = Solution()
    s = "aa"
    p = "a"
    print(solution.isMatch(s, p))

    s1 = "aa"
    p1 = "a*"
    print(solution.isMatch(s1, p1))

    s = "ab"
    p = ".*"
    print(solution.isMatch(s, p))