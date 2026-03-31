class ConnectFour:
    def __init__(self):
        self.EMPTY = '-'
        self.PLAYER_X = 'X'
        self.PLAYER_O = 'O'
        self.ROWS = 6
        self.COLUMNS = 7
        self.board = [['-', '-', '-', '-', '-', '-', '-'],
                    ['-', '-', '-', '-', '-', '-', '-'],
                    ['-', '-', '-', '-', '-', '-', '-'],
                    ['-', '-', '-', '-', '-', '-', '-'],
                    ['-', '-', '-', '-', '-', '-', '-'],
                    ['-', '-', '-', '-', '-', '-', '-']]
        self.to_play = self.PLAYER_X
        self.resultado = {'empate':3, 'PLAYER_X':1, 'PLAYER_O':2}
        self.height = [self.ROWS - 1] * self.COLUMNS
        self.WIN = 4
        self.last_played = []

    def create_board(self):
        board = []
        for i in range(self.ROWS):
            row = []
            for j in range(self.COLUMNS):
                row.append(self.EMPTY)
            board.append(row)
        return board

    def print_board(self, board):
        for r in reversed(board):
            print(" ".join(r))

    def copy_board(self, board):
        new_board = []
        for row in board:
            new_row = []
            for token in row:
                new_row.append(token)
            new_board.append(new_row)
        return new_board

    def drop_token(self, board, row, col, token):
        board[row][col] = token

    def is_valid_column(self, board, col):
        return 0 <= col < self.COLUMNS and board[self.ROWS - 1][col] == self.EMPTY

    def empty_row(self, board, col):
        for r in range(self.ROWS):
            if board[r][col] == self.EMPTY:
                return r
        return -1

    def win(self, board, token):
        for r in range(self.ROWS):
            for c in range(self.COLUMNS - 3):
                if board[r][c] == token and board[r][c+1] == token and board[r][c+2] == token and board[r][c+3] == token:
                    return True

        for r in range(self.ROWS - 3):
            for c in range(self.COLUMNS):
                if board[r][c] == token and board[r+1][c] == token and board[r+2][c] == token and board[r+3][c] == token:
                    return True

        for r in range(self.ROWS - 3):
            for c in range(self.COLUMNS - 3):
                if board[r][c] == token and board[r+1][c+1] == token and board[r+2][c+2] == token and board[r+3][c+3] == token:
                    return True

        for r in range(self.ROWS - 3):
            for c in range(3, self.COLUMNS):
                if board[r][c] == token and board[r+1][c-1] == token and board[r+2][c-2] == token and board[r+3][c-3] == token:
                    return True

        return False

    def complete(self):
        board = self.board
        for row in board:
            for cell in row:
                if cell == self.EMPTY:
                    return False
        return True
        self.EMPTY = '-'

    # FUNÇÕES PARA O MTCS
    def move(self, col):
        self.board[self.height[col]][col] = self.to_play
        self.last_played = [self.height[col], col]
        self.height[col] -= 1
        self.to_play = self.PLAYER_O if self.to_play == self.PLAYER_X else self.PLAYER_X

    # RETORNA UMA LISTA COM AS COLUNAS POSSÍVEIS
    def get_legal_moves(self):
        return [col for col in range(self.COLUMNS) if self.board[0][col] == self.EMPTY]

    # RETORNA A POSIÇÃO DE QUEM GANHOU
    def check_win(self):
        if len(self.last_played) > 0 and (self.win(self.board, self.PLAYER_X) or self.win(self.board, self.PLAYER_O)):
            return self.board[self.last_played[0]][self.last_played[1]]
        return 0

    def game_over(self):
        if self.win(self.board, self.PLAYER_X) or self.win(self.board, self.PLAYER_O) or self.complete()==True:
            return True
        return

    # AQUI ESTAMOS A USAR A CHECK_WIN
    def get_outcome(self):
        if len(self.get_legal_moves()) == 0 and self.check_win() == 0:
            return self.resultado['empate']

        return self.resultado['PLAYER_X'] if self.check_win() == self.resultado['PLAYER_X'] else self.resultado['PLAYER_O']
