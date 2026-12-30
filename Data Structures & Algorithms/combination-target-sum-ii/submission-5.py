class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        path = []
        output = []

        def backtrack(start):
            if sum(path) == target:
                output.append(path[:])
                return

            if sum(path) > target:
                return

            for i in range(start, len(candidates)):
                if i > start and candidates[i - 1] == candidates[i]:
                    continue

                path.append(candidates[i])
                backtrack(i + 1)
                path.pop()

        #all generated combinations are sorted
        candidates.sort()
        backtrack(0)

        return output