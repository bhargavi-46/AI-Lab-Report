from collections import deque

def is_valid(state):
    """Check if a state is valid."""
    m_left, c_left, b_pos = state
    m_right = 3 - m_left
    c_right = 3 - c_left
    # Check if cannibals outnumber missionaries on either bank
    if m_left > 0 and m_left < c_left:
        return False
    if m_right > 0 and m_right < c_right:
        return False
    # Check for valid numbers of missionaries and cannibals
    if not (0 <= m_left <= 3 and 0 <= c_left <= 3):
        return False
    return True

def get_successors(state):
    """Generate all valid successor states."""
    successors = []
    m_left, c_left, b_pos = state
    
    # Possible moves: (missionaries, cannibals)
    moves = [(1, 0), (2, 0), (0, 1), (0, 2), (1, 1)]
    
    for dm, dc in moves:
        if b_pos == 0:  # Boat is on the left bank
            new_state = (m_left - dm, c_left - dc, 1)
        else:  # Boat is on the right bank
            new_state = (m_left + dm, c_left + dc, 0)
        
        if is_valid(new_state):
            successors.append(new_state)
            
    return successors

def bfs():
    """Perform Breadth-First Search."""
    start_state = (3, 3, 0)
    goal_state = (0, 0, 1)
    
    queue = deque([(start_state, [start_state])])
    visited = {start_state}
    
    while queue:
        current_state, path = queue.popleft()
        
        if current_state == goal_state:
            return path
        
        for successor in get_successors(current_state):
            if successor not in visited:
                visited.add(successor)
                new_path = path + [successor]
                queue.append((successor, new_path))
                
    return None

# --- Main Execution ---
if __name__ == "__main__":
    solution_path = bfs()
    if solution_path:
        print("BFS Solution Found:")
        for i, state in enumerate(solution_path):
            print(f"Step {i}: {state}")
    else:
        print("No solution found.")