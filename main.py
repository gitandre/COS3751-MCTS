import math, random

# ------------------------ Connect Four ------------------------
ROWS, COLS = 6, 7
EMPTY, P1, P2 = 0, 1, -1

class Connect4:
    def __init__(self, board=None, player=P1):
        self.board = [row[:] for row in board] if board else [[EMPTY]*COLS for _ in range(ROWS)]
        self.player = player  # player to move: P1 or P2

    def clone(self):
        return Connect4(self.board, self.player)

    def legal_moves(self):
        return [c for c in range(COLS) if self.board[0][c] == EMPTY]

    def play(self, col):
        g = self.clone()
        for r in range(ROWS-1, -1, -1):
            if g.board[r][col] == EMPTY:
                g.board[r][col] = g.player
                g.player = -g.player
                return g
        raise ValueError("Column full")

    def is_terminal(self):
        return self.winner() is not None or not self.legal_moves()

    def winner(self):
        b = self.board
        lines = []
        # horizontal
        for r in range(ROWS):
            for c in range(COLS-3):
                lines.append([b[r][c+i] for i in range(4)])
        # vertical
        for c in range(COLS):
            for r in range(ROWS-3):
                lines.append([b[r+i][c] for i in range(4)])
        # diag /
        for r in range(3, ROWS):
            for c in range(COLS-3):
                lines.append([b[r-i][c+i] for i in range(4)])
        # diag \
        for r in range(ROWS-3):
            for c in range(COLS-3):
                lines.append([b[r+i][c+i] for i in range(4)])
        for L in lines:
            s = sum(L)
            if s == 4:  return P1
            if s == -4: return P2
        return None

# ------------------------ MCTS (UCT / UCB1) ------------------------
class Node:
    """One node in the MCTS search tree.

    Book terminology:
      - N(n): number of playouts (visits) through node n
      - U(n): total utility accumulated at n (from the perspective of the player to move at n)
      - Children are expanded lazily via EXPAND
    """
    __slots__ = ("state", "parent", "move", "children", "untried", "N", "U")

    def __init__(self, state: Connect4, parent=None, move=None):
        self.state   = state
        self.parent  = parent
        self.move    = move          # the move that led from parent -> this node
        self.children = []           # list[Node]
        self.untried  = state.legal_moves()
        self.N = 0                   # N(n): visit count / playouts through n
        self.U = 0.0                 # U(n): total utility accumulated at n

    def is_terminal(self):
        return self.state.is_terminal()

    def is_fully_expanded(self):
        return len(self.untried) == 0

    def expand_one(self):
        """EXPANSION: take one untried move, create & link the child node."""
        m = self.untried.pop()           # pick a move (could randomize or order)
        child_state = self.state.play(m)
        child = Node(child_state, parent=self, move=m)
        self.children.append(child)
        return child

def UCB1(child: Node, C: float) -> float:
    """UCT selection score for a child node."""
    # parent must have at least 1 visit if we are selecting among its children
    Q = 0.0 if child.N == 0 else (child.U / child.N)   # exploitation term = average utility
    # exploration term: C * sqrt( ln N(parent) / N(child) )
    # for unvisited children, return +inf so each child is tried once
    if child.N == 0:
        return float('inf')
    parentN = max(1, child.parent.N)
    return Q + C * math.sqrt(math.log(parentN) / child.N)

class MCTS:
    def __init__(self, iterations=1000, C=math.sqrt(2)):
        self.iterations = iterations
        self.C = C

    def calc_best_move(self, root_state: Connect4) -> int:

        """MONTE-CARLO-TREE-SEARCH(state) -> action with highest number of playouts."""
        root = Node(root_state)

        for _ in range(self.iterations):
            node = root
            path = [node]

            # 1) SELECTION: descend using UCB1 while fully expanded and non-terminal
            while node.is_fully_expanded() and not node.is_terminal():
                node = max(node.children, key=lambda c: UCB1(c, self.C))
                path.append(node)

            # 2) EXPANSION: expand one child if possible (non-terminal & has untried)
            if not node.is_terminal() and not node.is_fully_expanded():
                node = node.expand_one()
                path.append(node)

            # 3) SIMULATION (playout/rollout) from this node's state
            result = self.rollout(node.state)

            # 4) BACK-PROPAGATION: update U(n), N(n) along the path
            # result is from the perspective of the player-to-move at path[-1];
            # flip sign each step so that U(n) is from the perspective of the player to move at n.
            for v in reversed(path):
                v.N += 1
                v.U += result
                result = -result

        # Return the action whose child has the highest N (number of playouts), per the textbook
        if not root.children:
            # no legal moves (terminal at root)
            return None
        best_child = max(root.children, key=lambda c: c.N)
        return best_child.move

    # --- Playout policy (simple, lightly center-biased random) ---
    def rollout(self, state: Connect4) -> float:

        cur = state.clone()
        # Perspective is the player to move at rollout start
        perspective = cur.player
        while not cur.is_terminal():
            moves = cur.legal_moves()

            # bias toward center columns a little
            moves.sort(key=lambda c: -abs(c - 3))
            cur = cur.play(random.choice(moves))

        w = cur.winner()
        if w is None:
            return 0.0
        return 1.0 if w == perspective else -1.0

# ------------------------ Demo ------------------------
def print_board(g):
    sym = {P1:'X', P2:'O', EMPTY:'.'}
    for r in range(ROWS):
        print(' '.join(sym[g.board[r][c]] for c in range(COLS)))
    print()

if __name__ == "__main__":
    game = Connect4()
    mcts = MCTS(iterations=1000, C=math.sqrt(2))  # textbook default C ≈ √2 (instantiate MCTS class)

    while not game.is_terminal():
        print_board(game)
        move = mcts.calc_best_move(game) # the entire algorithm all 4 main steps happen here?
        print(f"AI ({'X' if game.player==P1 else 'O'}) plays column {move}")
        game = game.play(move)

    print_board(game)
    w = game.winner()
    print("🌟🌟🌟Winner:", "X" if w==P1 else ("O" if w==P2 else "Draw"),"🌟🌟🌟")
