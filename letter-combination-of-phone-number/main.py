class Solution:
    def letterCombinations(self, digits: str) -> list[str]:
        values = {
            '2': 'abc',
            '3': 'def',
            '4': 'ghi',
            '5': 'jkl',
            '6': 'mno',
            '7': 'pqrs',
            '8': 'tuv',
            '9': 'wxyz'
        }

        if not digits:
            return []
        if len(digits) < 1 and len(digits) > 4:
            return []

        charlist = []
        for digit in digits:
            if digit in values:
                charlist.append(values[digit])

        final = [""]

        for letters in charlist:
            next_combinations = []
            for prefix in final:
                for letter in letters:
                    next_combinations.append(prefix + letter)
            final = next_combinations

        return final

solution = Solution()
digits = "23"
print(solution.letterCombinations(digits))

digits = "2"
print(solution.letterCombinations(digits))