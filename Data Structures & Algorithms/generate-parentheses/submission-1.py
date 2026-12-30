class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        output = []

        def backtrack(open_count, close_count, path):
            #base case
            if open_count == n and close_count == n:
                output.append(path)
                return

            #choices
            if open_count < n:
                backtrack(open_count + 1, close_count, path + "(")

            if close_count < open_count:
                backtrack(open_count, close_count + 1, path + ")")

        backtrack(0, 0, "")

        return output