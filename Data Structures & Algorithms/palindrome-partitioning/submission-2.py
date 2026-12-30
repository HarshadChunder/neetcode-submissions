class Solution:
    def partition(self, s: str) -> List[List[str]]:
        path = []
        output = []

        def backtrack(start):
            if not all(word == word[::-1] for word in path):
                return 

            if all(word == word[::-1] for word in path) and start == len(s):
                output.append(path[:])

            for i in range(start, len(s)):
                path.append(s[start: i + 1])
                backtrack(i + 1)
                path.pop()

        backtrack(0)

        return output