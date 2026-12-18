def khord_kardan(coins, mablagh):
    dp = [mablagh + 1] * (mablagh + 1)
    dp[0] = 0
    picked = [-1] * (mablagh + 1)

    for i in range(1, mablagh + 1):
        for c in coins:
            if c <= i and dp[i - c] + 1 < dp[i]:
                dp[i] = dp[i - c] + 1
                picked[i] = c

    if dp[mablagh] > mablagh:
        return -1, []

    used = []
    temp = mablagh
    while temp > 0:
        used.append(picked[temp])
        temp = temp - picked[temp]

    return dp[mablagh], used

m = int(input("How many coin types? "))
coins = []
for i in range(m):
    c = int(input("Coin " + str(i + 1) + ": "))
    coins.append(c)

mablagh = int(input("Amount: "))

tedad, used = khord_kardan(coins, mablagh)
if tedad == -1:
    print("Can't make this amount")
else:
    print("Min coins:", tedad)
    print("Coins used:", used)
