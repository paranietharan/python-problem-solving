class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        l = len(s)
        j = 0
        for i in range(len(p)):
            if p[i] == '*':
                return True
            if j < l and (p[i] == s[j] or p[i] == ','):
                j += 1
                if j == l:
                    return True
                continue

        return False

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