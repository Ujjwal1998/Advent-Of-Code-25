import sys

ans = 0
grid = []
with open(sys.argv[1]) as file:
    for line in file:
        grid.append(list(line.strip()))
C, R = len(grid), len(grid[0])


def is_forklift(r, c):
    dir_x = [-1, -1, 0, 1, 1, 1, 0, -1]
    dir_y = [0, 1, 1, 1, 0, -1, -1, -1]
    counter = 0
    for i in range(len(dir_x)):
        new_row = r + dir_x[i]
        new_col = c + dir_y[i]
        if new_row < 0 or new_row >= R or new_col < 0 or new_col >= C:
            continue
        if grid[new_col][new_row] == "@":
            counter += 1
    return 1 if counter < 4 else 0


while True:
    current = 0
    for cols in range(C):
        for rows in range(R):
            element = grid[cols][rows]
            if grid[cols][rows] == "@":
                if is_forklift(rows, cols) == 1:
                    ans += 1
                    current += 1
                    grid[cols][rows] = "x"
    if current == 0:
        break
print("ANSWER", ans)
