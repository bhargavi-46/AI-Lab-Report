import heapq

class PuzzleNode:
    def __init__(self, state, parent=None, move="", depth=0):
        self.state = state
        self.parent = parent
        self.move = move
        self.depth = depth
        self.cost = self.depth + self.heuristic()

    def __lt__(self, other):
        return self.cost < other.cost

    def find_blank(self):
        """Finds the position of the blank tile (0)."""
        for i in range(3):
            for j in range(3):
                if self.state[i][j] == 0:
                    return i, j
        return None

    def heuristic(self):
        """Manhattan distance heuristic."""
        distance = 0
        goal_state = [[1, 2, 3], [4, 5, 6], [7, 8, 0]]
        for i in range(3):
            for j in range(3):
                tile = self.state[i][j]
                if tile != 0:
                    goal_pos = divmod(tile - 1, 3)
                    distance += abs(i - goal_pos[0]) + abs(j - goal_pos[1])
        return distance

    def get_successors(self):
        """Generates successor nodes."""
        successors = []
        row, col = self.find_blank()
        moves = {'U': (-1, 0), 'D': (1, 0), 'L': (0, -1), 'R': (0, 1)}

        for move, (dr, dc) in moves.items():
            new_row, new_col = row + dr, col + dc
            if 0 <= new_row < 3 and 0 <= new_col < 3:
                new_state = [row[:] for row in self.state]
                new_state[row][col], new_state[new_row][new_col] = \
                    new_state[new_row][new_col], new_state[row][col]
                successors.append(PuzzleNode(new_state, self, move, self.depth + 1))
        return successors

def solve_puzzle(initial_state):
    """Solves the 8-Puzzle using A* search."""
    start_node = PuzzleNode(initial_state)
    frontier = []
    heapq.heappush(frontier, start_node)
    explored = set()

    while frontier:
        current_node = heapq.heappop(frontier)
        
        if current_node.state == [[1, 2, 3], [4, 5, 6], [7, 8, 0]]:
            path = []
            while current_node.parent:
                path.append(current_node.move)
                current_node = current_node.parent
            return path[::-1]

        explored.add(tuple(map(tuple, current_node.state)))
        
        for successor in current_node.get_successors():
            if tuple(map(tuple, successor.state)) not in explored:
                heapq.heappush(frontier, successor)

    return None

# --- Main Execution ---
if __name__ == "__main__":
    # Example initial state (must be solvable)
    initial_puzzle_state = [
        [1, 2, 3],
        [4, 0, 6],
        [7, 5, 8]
    ]

    solution = solve_puzzle(initial_puzzle_state)
    if solution:
        print("Solution found!")
        print("Moves:", " -> ".join(solution))
    else:
        print("No solution found.")