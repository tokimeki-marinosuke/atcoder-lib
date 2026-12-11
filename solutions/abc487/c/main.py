from collections import deque

N = int(input())
A = [list(map(int, input().split())) for _ in range(N)]

dist = [[-1] * N for _ in range(N)]
dist[0][0] = 1

Q = deque([(0, 0)])

while Q:
    y, x = Q.popleft()

    for dy, dx in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
        ny = y + dy
        nx = x + dx

        if not (0 <= ny < N and 0 <= nx < N):
            continue

        if dist[ny][nx] != -1:
            continue

        if dist[y][x] % 2 == 1:
            if A[ny][nx] >= A[y][x]:
                continue
        else:
            if A[ny][nx] <= A[y][x]:
                continue

        dist[ny][nx] = dist[y][x] + 1
        Q.append((ny, nx))

print(dist[N-1][N-1])
