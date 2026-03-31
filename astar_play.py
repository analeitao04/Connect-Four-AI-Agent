from connectfour import ConnectFour
from astar import Astar

def game():

    state = ConnectFour()
    board = state.board

    while True:
        state.print_board(board)
        while True:
            try:
                col_X = int(input("Escolhe uma coluna entre 0 e 6: "))
                if 0 <= col_X < state.COLUMNS:
                    if state.is_valid_column(board, col_X):
                        break
                    else:
                        print("Esta coluna está completa! Tenta outra vez.")
                else:
                    print("Esta coluna é inválida! Tenta outra vez.")
            except ValueError:
                print("Esta entrada é inválida! Por favor, escolhe uma coluna de 0 a 6:")

        row_X = state.empty_row(board, col_X)
        state.drop_token(board, row_X, col_X, state.PLAYER_X)

        if state.win(board, state.PLAYER_X):
            state.print_board(board)
            print(" O jogador X ganhou!!!")
            break

        if state.complete():
            state.print_board(board)
            print("Empate")
            break

        # Computador
        res = Astar.astar(board, True)

        if res is None:
            print("O tabuleiro está completo.")
            break

        col_O = res.move
        row_O = state.empty_row(board, col_O)
        state.drop_token(board, row_O, col_O, state.PLAYER_O)

        if state.win(board, state.PLAYER_O):
            connect_four.print_board(board)
            print("O jogador O ganhou!!!")
            break

        if state.complete():
            state.print_board(board)
            print("Empate")
            break

if __name__ == "__main__":
    game()
