class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        path = []
        output = []

        def backtrack():
            if len(path) == len(nums):
                output.append(path[:])

            for num in nums:
                if num in path:
                    continue
                path.append(num)
                backtrack()
                path.pop()

        backtrack()

        return output