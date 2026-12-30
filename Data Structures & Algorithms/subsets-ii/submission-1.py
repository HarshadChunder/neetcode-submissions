class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        path = []
        output = []

        def backtrack(start):
            output.append(path[:])

            for i in range(start, len(nums)):
                if i > start and nums[i - 1] == nums[i]:
                    continue

                path.append(nums[i])
                backtrack(i + 1)
                path.pop()

        nums.sort()
        backtrack(0)

        return output