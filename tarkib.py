def tarkib(n, k):
    if k < 0 or k > n:
        return 0

    dp = []
    for i in range(n + 1):
        dp.append([0] * (k + 1))

    for i in range(n + 1):
        for j in range(min(i, k) + 1):
            if j == 0 or j == i:
                dp[i][j] = 1
            else:
                dp[i][j] = dp[i - 1][j - 1] + dp[i - 1][j]

    return dp[n][k]

n = int(input("n: "))
k = int(input("k: "))
print("javab:", tarkib(n, k))