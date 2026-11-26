class Solution:
    def maxArea(self, height: list[int]) -> int:
        n = len(height)

        if not 2 <= n <= 10**5:
            return 0

        if any(not 0 <= value <= 10**4 for value in height):
            raise ValueError("height must be between 0 and 10000")

        left = 0
        right = n - 1
        max_area = 0

        while left < right:
            area = min(height[left], height[right]) * (right - left)
            max_area = max(max_area, area)

            if height[left] <= height[right]:
                left += 1
            else:
                right -= 1

        return max_area

if __name__ == "__main__":
    solution = Solution()
    print(solution.maxArea([1,8,6,2,5,4,8,3,7]))
    print(solution.maxArea([1,1]))