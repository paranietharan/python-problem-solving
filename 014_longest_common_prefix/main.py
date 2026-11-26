class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        lcp = ""
        ref = strs[0]

        for i in range(len(ref)):
            for j in range(1, len(strs)):
                if i >= len(strs[j]) or ref[i] != strs[j][i]:
                    return lcp
            lcp += ref[i]

        return lcp

    def longestCommonPrefixBestSol(self, strs):
        p = strs[0]
        for s in strs[1:]:
            while not s.startswith(p):
                p = p[:-1]
        return p

if __name__ == "__main__":
    sol = Solution()
    strs = ["flower", "flow", "flight"]
    print(sol.longestCommonPrefix(strs))

    strs = ["dog", "racecar", "car"]
    print(sol.longestCommonPrefix(strs))