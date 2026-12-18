board = [
["5","3",".",".","7",".",".",".","."],
["6",".",".","1","9","5",".",".","."],
[".","9","8",".",".",".",".","6","."],
["8",".",".",".","6",".",".",".","3"],
["4",".",".","8",".","3",".",".","1"],
["7",".",".",".","2",".",".",".","6"],
[".","6",".",".",".",".","2","8","."],
[".",".",".","4","1","9",".",".","5"],
[".",".",".",".","8",".",".","7","9"]
]
valid = True
for i in range(9):
    row = []
    col = []
    for j in range(9):
        if board[i][j] != '.':
            if board[i][j] in row:
                valid = False
            row.append(board[i][j])

        if board[j][i] != '.':
            if board[j][i] in col:
                valid = False
            col.append(board[j][i])
for i in range(0, 9, 3):
    for j in range(0, 9, 3):
        box = []
        for r in range(i, i+3):
            for c in range(j, j+3):
                if board[r][c] != '.':
                    if board[r][c] in box:
                        valid = False
                    box.append(board[r][c])

print(valid)