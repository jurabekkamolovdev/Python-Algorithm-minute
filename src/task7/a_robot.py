import sys

N, M = map(int, sys.stdin.readline().split())  # ma'lumotlarni o'qib olish

grid = [list(map(int, sys.stdin.readline().split())) for _ in range(N)]

dp = [[0] * M for _ in range(N)]  # jadvalini yaratish

dp[0][0] = grid[0][0]

for i in range(1, N):  # 1-ustun bo'ylab hisoblash
    dp[i][0] = dp[i-1][0] + grid[i][0]

for j in range(1, M):  # 1-satr bo'ylab hisoblash
    dp[0][j] = dp[0][j-1] + grid[0][j]


for i in range(1, N):   # Qolgan qismni hisoblash
    for j in range(1, M):
        dp[i][j] = grid[i][j] + max(dp[i-1][j], dp[i][j-1])

print(dp[N-1][M-1])
