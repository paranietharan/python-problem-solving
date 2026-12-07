
class Solution:
    def searchRange(self, nums: list[int], target: int) -> list[int]:

        def findFirst():
            left = 0
            right = len(nums) - 1
            result = -1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] == target:
                    result = mid
                    right = mid - 1  # Search further left

                elif nums[mid] < target:
                    left = mid + 1

                else:
                    right = mid - 1

            return result

        def findLast():
            left = 0
            right = len(nums) - 1
            result = -1

            while left <= right:
                mid = (left + right) // 2

                if nums[mid] == target:
                    result = mid
                    left = mid + 1  # Search further right

                elif nums[mid] < target:
                    left = mid + 1

                else:
                    right = mid - 1

            return result

        return [findFirst(), findLast()]



if __name__ == "__main__":
    solution = Solution()
    print(solution.searchRange([5,7,7,8,8,10], 8))
    print(solution.searchRange([5,7,7,8,8,10], 6))
    print(solution.searchRange([], 0))