class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        values = sorted(nums)
        triplets = []

        for i in range(len(values) - 2):
            if values[i] > 0:
                break

            if i > 0 and values[i] == values[i - 1]:
                continue

            left = i + 1
            right = len(values) - 1

            while left < right:
                total = values[i] + values[left] + values[right]

                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    triplets.append([values[i], values[left], values[right]])
                    left += 1
                    right -= 1

                    while left < right and values[left] == values[left - 1]:
                        left += 1
                    while left < right and values[right] == values[right + 1]:
                        right -= 1

        return triplets