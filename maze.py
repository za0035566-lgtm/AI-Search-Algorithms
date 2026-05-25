import random
from collections import deque

# ===============================
# Maze Generation
# ===============================
def generate_random_maze(size=8, obstacle_density=0.3):
    """Generate a random maze with obstacles that is always solvable"""

    def is_solvable(grid, start, goal):
        """Check if there's a path from start to goal using BFS"""
        rows, cols = len(grid), len(grid[0])
        visited = set([start])
        queue = deque([start])

        while queue:
            x, y = queue.popleft()
            if (x, y) == goal:
                return True

            for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
                nx, ny = x + dx, y + dy
                if (0 <= nx < rows and 0 <= ny < cols and
                    (nx, ny) not in visited and grid[nx][ny] != 'X'):
                    visited.add((nx, ny))
                    queue.append((nx, ny))
        return False
 # Keep trying until we get a solvable maze
    max_retries = 100
    for _ in range(max_retries):
        grid = [['.' for _ in range(size)] for _ in range(size)]

        # Set start and goal
        start = (0, 0)
        goal = (size - 1, size - 1)
        grid[start[0]][start[1]] = 'S'
        grid[goal[0]][goal[1]] = 'G'

        # Add random obstacles
        total_cells = size * size
        obstacle_count = int(total_cells * obstacle_density)

        placed_obstacles = 0
        max_attempts = total_cells * 2

        while placed_obstacles < obstacle_count and max_attempts > 0:
            x = random.randint(0, size - 1)
            y = random.randint(0, size - 1)

            if (x, y) != start and (x, y) != goal and grid[x][y] == '.':
                grid[x][y] = 'X'
                placed_obstacles += 1

            max_attempts -= 1

        # Check if solvable
        if is_solvable(grid, start, goal):
            return grid, start, goal

    # Fallback: return empty maze
    grid = [['.' for _ in range(size)] for _ in range(size)]
    grid[0][0] = 'S'
    grid[size-1][size-1] = 'G'
    return grid, start, goal

# ===============================
# Helper Functions
# ===============================
def is_valid(x, y, grid):
    """Check if a position is valid (within bounds and not an obstacle)"""
    rows = len(grid)
    cols = len(grid[0])
    return 0 <= x < rows and 0 <= y < cols and grid[x][y] != 'X'
def reconstruct_path(parent, goal):
    """Reconstruct the path from start to goal"""
    path = []
    node = goal
    while node in parent:
        path.append(node)
        node = parent[node]
    path.reverse()
    return path

def manhattan_distance(pos1, pos2):
    """Calculate Manhattan distance heuristic"""
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
import random
from collections import deque

# ===============================
# Maze Generation
# ===============================
def generate_random_maze(size=8, obstacle_density=0.3):
    """Generate a random maze with obstacles that is always solvable"""

    def is_solvable(grid, start, goal):
        """Check if there's a path from start to goal using BFS"""
        rows, cols = len(grid), len(grid[0])
        visited = set([start])
        queue = deque([start])

        while queue:
            x, y = queue.popleft()
            if (x, y) == goal:
                return True

            for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
                nx, ny = x + dx, y + dy
                if (0 <= nx < rows and 0 <= ny < cols and
                    (nx, ny) not in visited and grid[nx][ny] != 'X'):
                    visited.add((nx, ny))
                    queue.append((nx, ny))
        return False
     # Keep trying until we get a solvable maze
    max_retries = 100
    for _ in range(max_retries):
        grid = [['.' for _ in range(size)] for _ in range(size)]

        # Set start and goal
        start = (0, 0)
        goal = (size - 1, size - 1)
        grid[start[0]][start[1]] = 'S'
        grid[goal[0]][goal[1]] = 'G'

        # Add random obstacles
        total_cells = size * size
        obstacle_count = int(total_cells * obstacle_density)

        placed_obstacles = 0
        max_attempts = total_cells * 2

        while placed_obstacles < obstacle_count and max_attempts > 0:
            x = random.randint(0, size - 1)
            y = random.randint(0, size - 1)

            if (x, y) != start and (x, y) != goal and grid[x][y] == '.':
                grid[x][y] = 'X'
                placed_obstacles += 1

            max_attempts -= 1

        # Check if solvable
        if is_solvable(grid, start, goal):
            return grid, start, goal
 # Fallback: return empty maze
    grid = [['.' for _ in range(size)] for _ in range(size)]
    grid[0][0] = 'S'
    grid[size-1][size-1] = 'G'
    return grid, start, goal

# ===============================
# Helper Functions
# ===============================
def is_valid(x, y, grid):
    """Check if a position is valid (within bounds and not an obstacle)"""
    rows = len(grid)
    cols = len(grid[0])
    return 0 <= x < rows and 0 <= y < cols and grid[x][y] != 'X'

def reconstruct_path(parent, goal):
    """Reconstruct the path from start to goal"""
    path = []
    node = goal
    while node in parent:
        path.append(node)
        node = parent[node]
    path.reverse()
    return path

def manhattan_distance(pos1, pos2):
    """Calculate Manhattan distance heuristic"""
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])
def grid_to_graph(grid):
    """Convert grid to graph"""
    rows = len(grid)
    cols = len(grid[0])
    graph = {}

    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]

    for i in range(rows):
        for j in range(cols):
            if grid[i][j] != 'X':
                neighbors = []
                for dx, dy in directions:
                    ni, nj = i + dx, j + dy
                    if (0 <= ni < rows and 0 <= nj < cols and
                        grid[ni][nj] != 'X'):
                        neighbors.append((ni, nj))
                graph[(i, j)] = neighbors

    return graph
import networkx as nx
import matplotlib.pyplot as plt

def visualize_graph(grid, graph):
    """Visualize the graph """
    G = nx.Graph()

    # Add edges
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            G.add_edge(node, neighbor)

    # Positions for plotting
    pos = {node: (node[1], -node[0]) for node in graph.keys()}  # x=col, y=-row

    plt.figure(figsize=(7,7))

    # Draw walls first
    rows = len(grid)
    cols = len(grid[0])
    wall_x, wall_y = [], []
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 'X':
                wall_x.append(j)
                wall_y.append(-i)
    plt.scatter(wall_x, wall_y, s=600, c='black', label='Wall')
  # Draw nodes (free cells) with colors
    node_list = list(graph.keys())
    node_colors = []
    for node in node_list:
        if grid[node[0]][node[1]] == 'S':
            node_colors.append('green')
        elif grid[node[0]][node[1]] == 'G':
            node_colors.append('yellow')
        else:
            node_colors.append('lightblue')

    nx.draw(G, pos, nodelist=node_list, node_color=node_colors, with_labels=True, node_size=600)

    plt.title("Graph Representation of Maze/Grid")
    plt.show()

# Generate maze and graph
grid, start, goal = generate_random_maze(5, 0.5)
graph = grid_to_graph(grid)

# Visualize
visualize_graph(grid, graph)