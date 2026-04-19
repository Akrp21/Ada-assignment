# Task 4: 0/1 Knapsack

import time, random, matplotlib.pyplot as plt

def knapsack(W,wt,val):
    n=len(wt)
    dp=[[0]*(W+1) for _ in range(n+1)]
    for i in range(1,n+1):
        for w in range(W+1):
            if wt[i-1]<=w:
                dp[i][w]=max(val[i-1]+dp[i-1][w-wt[i-1]], dp[i-1][w])
            else:
                dp[i][w]=dp[i-1][w]
    return dp[n][W]

sizes=[5,10,15,20,25]; times=[]
for s in sizes:
    wt=[random.randint(1,30) for _ in range(s)]
    val=[random.randint(10,200) for _ in range(s)]
    st=time.perf_counter(); knapsack(50,wt,val)
    times.append(time.perf_counter()-st)

plt.plot(sizes,times,'o-'); plt.show()