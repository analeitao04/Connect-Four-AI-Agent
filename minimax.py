from connectfour import ConnectFour
from copy import deepcopy

class Minimax:
    class Node:
        def __init__(self, board, parent, move):
            self.board = board
            self.parent = parent
            self.move = move

        def __eq__(self, other):
            return self.board == other.board

        def __hash__(self):
            return hash(str(self.board))

    def minimax(self, node, depth, alpha, beta, maximizingPlayer):
        if depth == 0 or ConnectFour().win(node.board, ConnectFour().PLAYER_X) or ConnectFour().win(node.board, ConnectFour().PLAYER_O) or ConnectFour().complete(): #game == 0 ou game over ou ja ganhou ou empate
            return Minimax().static_evaluation(node.board), node.move

        if maximizingPlayer:
            maxEval = float('-inf') #maxEval = -infinito
            bestPlay = None
            for child in Minimax().create_child(node, ConnectFour().PLAYER_X):
                eval, _ = Minimax().minimax(child, depth - 1, alpha, beta, False)
                if eval > maxEval:
                    maxEval = eval
                    bestPlay = child.move
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
            return maxEval, bestPlay
        else:
            minEval = float('inf') #minEval = +infinito
            bestPlay = None
            for child in Minimax().create_child(node, ConnectFour().PLAYER_O):
                eval, _ = Minimax().minimax(child, depth - 1, alpha, beta, True)
                if eval < minEval:
                    minEval = eval
                    bestPlay = child.move
                beta = min(beta, eval)
                if beta <= alpha:
                    break
            return minEval, bestPlay

    def static_evaluation(self, board):
    # Avaliação estática do tabuleiro para o Connect 4.
        winner = ConnectFour().win(board, ConnectFour().PLAYER_X)
        winner2 = ConnectFour().win(board, ConnectFour().PLAYER_O)
        if winner == True:
            return 100  # Avaliação positiva para vitória do JOGADOR_X
        elif winner2 == True:
            return -100  # Avaliação negativa para vitória do JOGADOR_O
        else:
            return 0  # Empate ou jogo não finalizado

    def create_child(self, node, player):

        children = []
        for col in range(ConnectFour().COLUMNS):
            if ConnectFour().is_valid_column(node.board, col):
                row = ConnectFour().empty_row(node.board, col)
                new_board = ConnectFour().copy_board(node.board)
                ConnectFour().drop_token(new_board, row, col, player)
                new_node = self.Node(new_board, node, col)
                children.append(new_node)

        return children
