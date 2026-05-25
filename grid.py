import random
from collections import deque
import matplotlib.pyplot as plt

# ===============================
# Grid Generation
# ===============================
def generate_grid(size=8, obstacle_density=0.3):
    """Generate a solvable grid pathfinding problem"""

    def has_path(grid, start, goal):
        """Check if path exists using BFS"""
        visited = {start}
        queue = deque([start])

        while queue:
            x, y = queue.popleft()
            if (x, y) == goal:
                return True

            for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
                nx, ny = x + dx, y + dy
                if (0 <= nx < size and 0 <= ny < size and
                    (nx, ny) not in visited and grid[nx][ny] != 'X'):
                    visited.add((nx, ny))
                    queue.append((nx, ny))
        return False

    # Try until we get a solvable grid
    for _ in range(100):
        grid = [['.' for _ in range(size)] for _ in range(size)]

        # Random start and goal
        start = (random.randint(0, size-1), random.randint(0, size-1))
        goal = (random.randint(0, size-1), random.randint(0, size-1))
        while start == goal:
            goal = (random.randint(0, size-1), random.randint(0, size-1))

        grid[start[0]][start[1]] = 'S'
        grid[goal[0]][goal[1]] = 'G'

        # Add obstacles
        num_obstacles = int(size * size * obstacle_density)
        for _ in range(num_obstacles * 2):
            x, y = random.randint(0, size-1), random.randint(0, size-1)
            if (x, y) != start and (x, y) != goal and grid[x][y] == '.':
                grid[x][y] = 'X'

        if has_path(grid, start, goal):
            return grid, start, goal

    # Fallback
    grid = [['.' for _ in range(size)] for _ in range(size)]
    grid[0][0], grid[size-1][size-1] = 'S', 'G'
    return grid, (0, 0), (size-1, size-1)

# ===============================
# Visualization
# ===============================
def visualize_grid(grid, start, goal):
    """Visualize the grid"""
    size = len(grid)
    fig, ax = plt.subplots(figsize=(8, 8))

    # Draw grid
    for i in range(size):
        for j in range(size):
            if grid[i][j] == 'X':
                ax.add_patch(plt.Rectangle((j, size-1-i), 1, 1, color='black'))
            elif grid[i][j] == 'S':
                ax.add_patch(plt.Rectangle((j, size-1-i), 1, 1, color='green'))
                ax.text(j+0.5, size-1-i+0.5, 'S', ha='center', va='center',
                       fontsize=20, fontweight='bold', color='white')
            elif grid[i][j] == 'G':
                ax.add_patch(plt.Rectangle((j, size-1-i), 1, 1, color='red'))
                ax.text(j+0.5, size-1-i+0.5, 'G', ha='center', va='center',
                       fontsize=20, fontweight='bold', color='white')
            else:
                ax.add_patch(plt.Rectangle((j, size-1-i), 1, 1,
                           color='lightblue', ec='gray', linewidth=0.5))

    # Grid lines
    for i in range(size + 1):
        ax.axhline(i, color='gray', linewidth=1)
        ax.axvline(i, color='gray', linewidth=1)

    ax.set_xlim(0, size)
    ax.set_ylim(0, size)
    ax.set_aspect('equal')
    ax.set_title(f'Grid Problem ({size}x{size})',
                fontsize=14, fontweight='bold')
    ax.axis('off')
    plt.tight_layout()
    plt.show()

# ===============================
# Helper Functions
# ===============================
def manhattan_distance(pos1, pos2):
    """Manhattan distance heuristic"""
    return abs(pos1[0] - pos2[0]) + abs(pos1[1] - pos2[1])

def is_valid(x, y, grid):
    """Check position """
    size = len(grid)
    return 0 <= x < size and 0 <= y < size and grid[x][y] != 'X'

def get_neighbors(pos, grid):
    """Get valid neighbors"""
    x, y = pos
    neighbors = []
    for dx, dy in [(0,1), (1,0), (0,-1), (-1,0)]:
        nx, ny = x + dx, y + dy
        if is_valid(nx, ny, grid):
            neighbors.append((nx, ny))
    return neighbors

# ===============================
# Run
# ===============================
grid, start, goal = generate_grid(size=8, obstacle_density=0.3)

print(f"Grid Size: 8x8")
print(f"Start: {start}")
print(f"Goal: {goal}")
print(f"Obstacles: {sum(row.count('X') for row in grid)}")

visualize_grid(grid, start, goal)