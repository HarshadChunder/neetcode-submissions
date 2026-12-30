class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        output = []
        found = False

        def backtrack(path, used, row, col):
            nonlocal found

            if (row, col) in used:
                return

            path += board[row][col]

            if path != word[:len(path)]:
               return
            if path == word:
                found = True
                return
                
            #only add in if we actually processed this node and it is currently part of the path
            used.add((row, col))

            #iterate over the rows
            if row < len(board) - 1:
                backtrack(path, used, row + 1, col)
            if row > 0:
                backtrack(path, used, row - 1, col)

            #iterate over the cols
            if col < len(board[row]) - 1:
                backtrack(path, used, row, col + 1)
            if col > 0:
                backtrack(path, used, row, col - 1)

            #guarentees removal of it from path once done processing
            used.remove((row, col))

        for i in range(len(board)):
            for j in range(len(board[i])):
                backtrack("", set(), i, j)

        return found         