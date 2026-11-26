class Solution:
    def isValid(self, s: str) -> bool:
        syntax = {
            ')': '(',
            ']': '[',
            '}': '{'
        }

        stack = []

        for char in s:
            if char in syntax:
                if not stack or stack[-1] != syntax[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)

        return not stack

solution = Solution()
s = "()"
print(solution.isValid(s))

s = "()[]{}"
print(solution.isValid(s))

s = "(]"
print(solution.isValid(s))

s = "([])"
print(solution.isValid(s))

s = "([)]"
print(solution.isValid(s))