class Solution:
    def romanToInt(self, s: str) -> int:
        values = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }

        total = 0
        for i, symbol in enumerate(s):
            current = values[symbol]

            if i + 1 < len(s) and current < values[s[i + 1]]:
                total -= current
            else:
                total += current

        return total

if __name__ == "__main__":
    solution = Solution()
    print(solution.romanToInt("III"))

    s = "LVIII"
    print(solution.romanToInt(s))

    s = "MCMXCIV"
    print(solution.romanToInt(s))