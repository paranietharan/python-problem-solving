class Solution:
    def intToRoman(self, num: int) -> str:
        if not 1 <= num <= 3999:
            return ""

        roman = ""

        # Process ones, tens, and hundreds from right to left.
        for one, five, ten in (("I", "V", "X"), ("X", "L", "C"), ("C", "D", "M")):
            num, digit = divmod(num, 10)
            roman = self.encode_digit(digit, one, five, ten) + roman

        # The remaining number is the thousands digit (0 through 3).
        return "M" * num + roman

    def encode_digit(self, digit: int, one: str, five: str, ten: str) -> str:
        if digit == 9:
            return one + ten
        if digit == 4:
            return one + five
        if digit >= 5:
            return five + one * (digit - 5)
        return one * digit


if __name__ == "__main__":
    solution = Solution()
    print(solution.intToRoman(3))     # III
    print(solution.intToRoman(3749))  # MMMDCCXLIX
    print(solution.intToRoman(58))    # LVIII
    print(solution.intToRoman(1994))  # MCMXCIV