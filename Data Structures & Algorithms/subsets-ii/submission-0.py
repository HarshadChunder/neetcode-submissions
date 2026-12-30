class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        path = []
        output = []

        def backtrack(start):
            if path not in output:
                output.append(path[:])

            for i in range(start, len(nums)):
                path.append(nums[i])
                backtrack(i + 1)
                path.pop()

        nums.sort()
        backtrack(0)

        return output