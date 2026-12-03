f = open('day3/input.txt')
grid = f.read().split("\n")
n=len(grid)

sq = 0
for c in range(n-1):
    for r in range(n-1):
        if grid[r][c] == "#":
            for k in range(1, n-c):
                cc = c + k
                rr = r + k
                if rr <= n-1:
                    if [grid[rr][cc], grid[r][cc], grid[rr][c]] == ['#', '#', '#']:
                        sq += 1
print('with no rotation:', sq)

#part 2
sq = 0
for c in range(n-1):
    for r in range(n-1):
        if grid[r][c] == "#":
            for k in range(1, n):
                cc = c + k
                rr = r + k
                if rr <= n-1:
                    for rot in range(k):
                        if 0<=r+rot<n and 0<=rr-rot<n and 0<=cc-1*rot<n and 0<=cc-2*rot<n and 0<=c-rot<n:
                            if [grid[r+rot][cc-rot], grid[rr][cc-2*rot], grid[rr-rot][c-rot]] == ['#', '#', '#']:
                                sq += 1
print('with rotation:', sq)