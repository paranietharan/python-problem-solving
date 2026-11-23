class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        values = sorted(nums)
        n = len(values)
        result = []

        for i in range(n - 3):
            if i > 0 and values[i] == values[i - 1]:
                continue

            for j in range(i + 1, n - 2):
                if j > i + 1 and values[j] == values[j - 1]:
                    continue

                left = j + 1
                right = n - 1

                while left < right:
                    total = (
                        values[i]
                        + values[j]
                        + values[left]
                        + values[right]
                    )

                    if total < target:
                        left += 1
                    elif total > target:
                        right -= 1
                    else:
                        result.append([
                            values[i],
                            values[j],
                            values[left],
                            values[right],
                        ])

                        left += 1
                        right -= 1

                        while left < right and values[left] == values[left - 1]:
                            left += 1

                        while left < right and values[right] == values[right + 1]:
                            right -= 1

        return result

if __name__ == "__main__":
    solution = Solution()
    nums = [1, 0, -1, 0, -2, 2]
    target = 0
    result = solution.fourSum(nums, target)
    print(result)

    nums = [2, 2, 2, 2, 2]
    target = 8
    result = solution.fourSum(nums, target)
    print(result)