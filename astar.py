from connectfour import ConnectFour
state = ConnectFour()

class Astar:
    def evaluate(segment):
        score = 0
        opponent_score = 0

        player_count = 0
        opponent_count = 0
        empty_count = 0

        for token in segment:
            if token == state.PLAYER_X:
                player_count += 1
            elif token == state.PLAYER_O:
                opponent_count += 1
            elif token == state.EMPTY:
                empty_count += 1

        if player_count == 4:
            score += 512
        elif player_count == 3 and empty_count == 1:
            score += 50
        elif player_count == 2 and empty_count == 2:
            score += 10
        elif player_count == 1 and empty_count == 3:
            score += 1

        if opponent_count == 4:
            opponent_score += 512
        elif opponent_count == 3 and empty_count == 1:
            opponent_score += 50
        elif opponent_count == 2 and empty_count == 2:
            opponent_score += 10
        elif opponent_count == 1 and empty_count == 3:
            opponent_score += 1

        return score, opponent_score

    def heuristic(board):
        score = 0
        for r in range(state.ROWS):
            for c in range(state.COLUMNS):
                if board[r][c] == state.EMPTY:
                    continue
                if c <= state.COLUMNS - state.WIN:
                    segment = board[r][c:c+state.WIN]
                    player_score, opponent_score = Astar.evaluate(segment)
                    score += player_score
                    score -= opponent_score
                if r <= state.ROWS - state.WIN:
                    segment = [board[r][c] for r in range(r, r+state.WIN)]
                    player_score, opponent_score = Astar.evaluate(segment)
                    score += player_score
                    score -= opponent_score
                if c <= state.COLUMNS - state.WIN and r <= state.ROWS - state.WIN:
                    segment = [board[r+i][c+i] for i in range(state.WIN)]
                    player_score, opponent_score = Astar.evaluate(segment)
                    score += player_score
                    score -= opponent_score
                if c >= state.WIN - 1 and r <= state.ROWS - state.WIN:
                    segment = [board[r+i][c-i] for i in range(state.WIN)]
                    player_score, opponent_score = Astar.evaluate(segment)
                    score += player_score
                    score -= opponent_score
        return score

    class Node:
        def __init__(self, board, parent, move):
            self.board = board
            self.parent = parent
            self.move = move
            self.g = 0
            self.h = 0
            self.f = 0

        def __eq__(self, other):
            return self.board == other.board

        def __hash__(self):
            return hash(str(self.board))

    def astar(board, player):
        initial = Astar.Node(board, None, None)
        open_nodes = {initial}
        closed_nodes = set()

        while open_nodes:
            lowest_f = float('inf')
            for node in open_nodes:
                if node.f < lowest_f:
                    lowest_f = node.f
                    current = node

            open_nodes.remove(current)
            closed_nodes.add(current)

            if state.win(current.board, state.PLAYER_O if player else state.PLAYER_X):
                return current

            for child in Astar.create_child(current, player):
                explored = False
                for node in closed_nodes:
                    if child == node:
                        explored = True
                        break

                if not explored:
                    open_nodes.add(child)

        return None

    def create_child(node, player):
        children = []

        for col in range(state.COLUMNS):
            if state.is_valid_column(node.board, col):
                row = state.empty_row(node.board, col)
                new_board = state.copy_board(node.board)
                state.drop_token(new_board, row, col, state.PLAYER_O if player else state.PLAYER_X)
                new_node = Astar.Node(new_board, node, col)
                new_node.g = node.g + 1
                new_node.h = Astar.heuristic(new_board)
                new_node.f = new_node.g + new_node.h
                children.append(new_node)

        return children

    def return_path(node):
        path = []
        while node is not None:
            path.append(node)
            node = node.parent
        return list(reversed(path))
