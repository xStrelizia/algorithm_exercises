def kole_poshti(cap, vazn, arzesh, n):
    dp = []
    for i in range(n + 1):
        dp.append([0] * (cap + 1))

    for i in range(1, n + 1):
        for j in range(1, cap + 1):
            if vazn[i - 1] <= j:
                val1 = arzesh[i - 1] + dp[i - 1][j - vazn[i - 1]]
                val2 = dp[i - 1][j]
                if val1 > val2:
                    dp[i][j] = val1
                else:
                    dp[i][j] = val2
            else:
                dp[i][j] = dp[i - 1][j]

    return dp[n][cap]

n = int(input("Number of items: "))
vazn = []
arzesh = []

for i in range(n):
    w = int(input("Weight of item " + str(i + 1) + ": "))
    v = int(input("Value of item " + str(i + 1) + ": "))
    vazn.append(w)
    arzesh.append(v)

cap = int(input("Bag capacity: "))
print("Max value:", kole_poshti(cap, vazn, arzesh, n))