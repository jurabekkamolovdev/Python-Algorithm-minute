import sys

def read_matrix(filename):
    with open(filename, 'r') as f:
        return [list(map(int, line.split())) for line in f]

def dfs(matrix, visited, x, y, component):
    stack = [(x, y)]
    visited[x][y] = True
    component.append((x, y))
    
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
    
    while stack:
        cx, cy = stack.pop()
        for dx, dy in directions:
            nx, ny = cx + dx, cy + dy
            if 0 <= nx < len(matrix) and 0 <= ny < len(matrix) and not visited[nx][ny] and matrix[nx][ny] == 1:
                visited[nx][ny] = True
                stack.append((nx, ny))
                component.append((nx, ny))

def find_components(matrix):
    n = len(matrix)
    visited = [[False] * n for _ in range(n)]
    components = []
    
    for i in range(n):
        for j in range(n):
            if matrix[i][j] == 1 and not visited[i][j]:
                component = []
                dfs(matrix, visited, i, j, component)
                components.append(component)
    
    return components

def is_square(component):
    min_x = min(x for x, y in component)
    max_x = max(x for x, y in component)
    min_y = min(y for x, y in component)
    max_y = max(y for x, y in component)
    
    width = max_x - min_x + 1
    height = max_y - min_y + 1
    
    if width != height:
        return False
    
    expected_cells = width * width
    return len(component) == expected_cells

def count_shapes(matrix):
    components = find_components(matrix)
    squares, circles = 0, 0
    
    for component in components:
        if is_square(component):
            squares += 1
        else:
            circles += 1
    
    return squares, circles

def main():
    matrix = read_matrix("input.txt")
    squares, circles = count_shapes(matrix)
    print(squares, circles)

if __name__ == "__main__":
    main()
