import random
import time
import math
from copy import deepcopy
import math

from connectfour import ConnectFour
EXPLORATION = math.sqrt(2)

class Node:
    def __init__(self, move, parent, state=ConnectFour()):
        self.move = move
        self.parent = parent
        self.N = 0
        self.Q = 0
        self.children = {}
        self.outcome = state.PLAYER_X

    # ADDS CHILDRENS TO THE NODE
    def add_children(self, children: dict) -> None:
        for child in children:
            self.children[child.move] = child

    # CALCULATES DE UCB VALUE USING THE UCB FORMULA
    def value(self, explore: float = EXPLORATION):
        if self.N == 0:
            return 0 if explore == 0 else float('inf')
        else:
            return self.Q / self.N + explore * math.sqrt(math.log(self.parent.N) / self.N)


class MCTS:
    def __init__(self, state=ConnectFour()):
        self.root_state = deepcopy(state)
        self.root = Node(None, None)
        self.run_time = 0
        self.node_count = 0
        self.num_rollouts = 0

    # SELECTS A NODE USING THE UCB FORMULA
    def select_node(self) -> tuple:
        node = self.root
        state = deepcopy(self.root_state)

        while len(node.children) != 0:
            children = node.children.values()
            max_value = max(children, key=lambda n: n.value()).value()
            max_nodes = [n for n in children if n.value() == max_value]

            node = random.choice(max_nodes)
            state.move(node.move)

            if node.N == 0:
                return node, state

        if self.expand(node, state):
            node = random.choice(list(node.children.values()))
            state.move(node.move)

        return node, state

    # EXPANDS A NODE ADDING CHILDRENS
    def expand(self, parent: Node, state: ConnectFour) -> bool:
        if state.game_over():
            return False

        children = [Node(move, parent) for move in state.get_legal_moves()]
        parent.add_children(children)

        return True

    # SIMULATES A RANDOM GAME
    def roll_out(self, state: ConnectFour) -> int:
        while not state.game_over():
            state.move(random.choice(state.get_legal_moves()))

        return state.get_outcome()

    # UPDATES DE VALUES (Q) AND THE NUMBER OF VISITS
    def back_propagate(self, node: Node, turn: int, outcome: int, state: ConnectFour) -> None:

        # For the current player, not the next player
        reward = 0 if outcome == turn else 1

        while node is not None:
            node.N += 1
            node.Q += reward
            node = node.parent
            
            # for the next player
            if outcome == state.resultado['empate']:
                reward = 0
            else:
                reward = 1 - reward

    # PERFORMS THE MCTS
    def search(self, time_limit: int):
        start_time = time.process_time()

        num_rollouts = 0
        while time.process_time() - start_time < time_limit:
            node, state = self.select_node()
            outcome = self.roll_out(state)
            self.back_propagate(node, state.to_play, outcome, state)
            num_rollouts += 1

        run_time = time.process_time() - start_time
        self.run_time = run_time
        self.num_rollouts = num_rollouts

    # RETURNS THE BEST MOVE
    def best_move(self):
        if self.root_state.game_over():
            return -1

        max_value = max(self.root.children.values(), key=lambda n: n.N).N
        max_nodes = [n for n in self.root.children.values() if n.N == max_value]
        best_child = random.choice(max_nodes)

        return best_child.move

    # MAKES A MOVE IN THE GAME
    def move(self, move):
        if move in self.root.children:
            self.root_state.move(move)
            self.root = self.root.children[move]
            return

        self.root_state.move(move)
        self.root = Node(None, None)

    # RETURNS THE STATISTICS
    def statistics(self) -> tuple:
        return self.num_rollouts, self.run_time
