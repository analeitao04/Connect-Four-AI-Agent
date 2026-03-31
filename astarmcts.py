from connectfour import ConnectFour
from mcts import MCTS
from astar import Astar

def play():
    state = ConnectFour()
    mcts = MCTS(state)

    while not state.game_over():
        print("Jogada do jogador O, A*:")
        # Faz o print inicial do tabuleiro
        state.print_board(state.board)

        # Pede a resposta ao Astar
        res = Astar.astar(state.board, True)

        if res is None:
            print("O tabuleiro está completo.")
            break

        # Pões resposta no tabuleiro
        col_O = res.move
        row_O = state.empty_row(state.board, col_O)
        state.drop_token(state.board, row_O, col_O, state.PLAYER_O)
        mcts.move(col_O)

        # Faz print do tabuleiro
        print("Jogada do jogador X, MCTS:")
        state.print_board(state.board)

        if state.game_over():
            print("Player one won!")
            break

        print("Thinking...")

        # Pede as coisas ao mcts
        mcts.search(1)
        num_rollouts, run_time = mcts.statistics()
        print("Statistics: ", num_rollouts, "rollouts in", run_time, "seconds")
        move = mcts.best_move()

        print("MCTS chose move: ", move)

        col_X = move
        row_X = state.empty_row(state.board, col_X)
        state.drop_token(state.board, row_X, col_X, state.PLAYER_X)
        mcts.move(col_X)

        if state.game_over():
            print("Player two won!")
            break


if __name__ == "__main__":
    play()
