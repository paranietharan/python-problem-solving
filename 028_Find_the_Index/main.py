class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if needle == "":
            return 0

        for i in range(len(haystack) - len(needle) + 1):
            if haystack[i:i+len(needle)] == needle:
                return i

        return -1

solution = Solution()
print(solution.strStr("hello", "ll"))
print(solution.strStr("aaaaa", "bba"))

haystack = "sadbutsad"
needle = "sad"
print(solution.strStr(haystack, needle))

haystack = "leetcode"
needle = "leeto"
print(solution.strStr(haystack, needle))