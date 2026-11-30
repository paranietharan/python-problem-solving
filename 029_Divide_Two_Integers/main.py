class Solution:
    def divide(self, dividend: int, divisor: int) -> int:
        INT_MAX = (1 << 31) - 1
        INT_MIN = -(1 << 31)

        if dividend == INT_MIN and divisor == -1:
            return INT_MAX

        negative = (dividend < 0) != (divisor < 0)

        dividend = abs(dividend)
        divisor = abs(divisor)

        quotient = 0

        while dividend >= divisor:
            value = divisor
            multiple = 1

            while dividend >= (value << 1):
                value <<= 1
                multiple <<= 1

            dividend -= value
            quotient += multiple

        # Apply the sign
        if negative:
            quotient = -quotient

        # Clamp to 32-bit signed integer range
        return max(INT_MIN, min(INT_MAX, quotient))


solution = Solution()
dividend = 10
divisor = 3
print(solution.divide(dividend, divisor))

dividend = 7
divisor = -3
print(solution.divide(dividend, divisor))