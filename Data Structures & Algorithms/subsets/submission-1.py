class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        output = []
        path = []

        def backtrack(start):
            #base case
            if path not in output:
                output.append(path[:])

            #choices (append, backtrack, pop)
            for i in range(start, len(nums)):
                path.append(nums[i])
                # Guarantees no reorderings, and each element is used at most once
                backtrack(i + 1)
                path.pop()

        backtrack(0)

        return output