class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        path = []
        output = []

        def backtrack(start):
            # base case
            if sum(path) == target:
                output.append(path[:])
                return
            
            if sum(path) > target:
                return

            # choices
            for i in range(start, len(nums)):
                path.append(nums[i])
                # Guarentees no reorderings
                backtrack(i)
                path.pop()

        backtrack(0)

        return output