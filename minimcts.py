from connectfour import ConnectFour
from minimax import Minimax
from mcts import MCTS
from copy import deepcopy

def play():
    state = ConnectFour()
    mcts = MCTS(state)
    mcts_wins = 0
    astar_wins = 0

    for _ in range(20):  # Run the game 20 times
        state = ConnectFour()  # Reset the game state for each iteration
        mcts = MCTS(state)

        while not state.game_over():
            print("Jogada do jogador O, A*:")
            # Faz o print inicial do tabuleiro
            state.print_board(state.board)

            # Pede a resposta ao Astar
            _, column_O = Minimax().minimax(Minimax().Node(state.board, None, None), 4, float('-inf'), float('inf'), False)
            if column_O is not None:
                row_O = state.empty_row(state.board, column_O)
                state.drop_token(state.board, row_O, column_O, ConnectFour().PLAYER_O)
                mcts.move(column_O)

            # Faz print do tabuleiro
            print("Jogada do jogador X, MCTS:")
            state.print_board(state.board)

            if state.game_over():
                print("Player one won!")
                astar_wins += 1  # Increment A* wins count
                break

            print("Thinking...")

            # Pede as coisas ao mcts
            mcts.search(4)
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
                mcts_wins += 1  # Increment MCTS wins count
                break

    print("MCTS wins:", mcts_wins)
    print("A* wins:", astar_wins)

MCTS_1s = { 'MCTS_WINS' : 14, 'Minimax_WINS' : 6}
MCTS_2s = { 'MCTS_WINS' : 16, 'Minimax_WINS' : 4}
MCTS_3s = { 'MCTS_WINS' : 17, 'Minimax_WINS' : 3}
MCTS_4s = { 'MCTS_WINS' : 19, 'Minimax_WINS' : 1}
MCTS_5s = { 'MCTS_WINS' : 20, 'Minimax_WINS' : 0}


if __name__ == "__main__":
    play()
