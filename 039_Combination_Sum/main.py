from typing import List

class Solution:
    def combinationSum(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []
        current = []

        def backtrack(start, remaining):
            if remaining == 0:
                result.append(current.copy())
                return

            if remaining < 0:
                return

            for i in range(start, len(candidates)):
                current.append(candidates[i])

                # Use i again because the same number can be reused
                backtrack(i, remaining - candidates[i])

                # Backtrack: remove the last chosen number
                current.pop()

        backtrack(0, target)

        return result

if __name__ == "__main__":
    solution = Solution()
    candidates = [2, 3, 6, 7]
    target = 7
    print(solution.combinationSum(candidates, target))

    candidates = [2, 3, 5]
    target = 8
    print(solution.combinationSum(candidates, target))