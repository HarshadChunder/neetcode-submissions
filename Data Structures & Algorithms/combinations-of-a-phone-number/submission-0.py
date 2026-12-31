class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        num_to_letter = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"],
        }

        output = []

        def backtrack(start, path):
            if start == len(digits):
                output.append(path[:])
                return

            #iterate over the digits str using start as an index
            #append to the path
            #recursive call using start + 1
            #pop the path

            for i in range(len(num_to_letter[digits[start]])):
                backtrack(start + 1, path + num_to_letter[digits[start]][i])

        if not digits:
            return []
            
        backtrack(0, "")

        return output
