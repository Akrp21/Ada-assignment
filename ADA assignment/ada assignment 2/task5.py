# Task 5: TSP

import time, random, matplotlib.pyplot as plt
from itertools import permutations

def tsp(g):
    n=len(g); res=float('inf')
    for p in permutations(range(1,n)):
        path=[0]+list(p)+[0]
        cost=sum(g[path[i]][path[i+1]] for i in range(len(path)-1))
        res=min(res,cost)
    return res

sizes=[3,4,5,6]; times=[]
for n in sizes:
    g=[[0 if i==j else random.randint(10,50) for j in range(n)] for i in range(n)]
    st=time.perf_counter(); tsp(g)
    times.append(time.perf_counter()-st)

plt.plot(sizes,times,'o-'); plt.show()