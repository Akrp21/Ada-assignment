# Task 3: Fractional Knapsack

import time, random, matplotlib.pyplot as plt

def fractional_knapsack(w,v,c):
    items=sorted([(v[i]/w[i],w[i],v[i]) for i in range(len(w))], reverse=True)
    val=0
    for r,wt,va in items:
        if c>=wt: c-=wt; val+=va
        else: val+=r*c; break
    return val

sizes=[10,20,30,40,50,60,70]; times=[]
for s in sizes:
    w=[random.randint(1,50) for _ in range(s)]
    v=[random.randint(10,200) for _ in range(s)]
    st=time.perf_counter(); fractional_knapsack(w,v,100)
    times.append(time.perf_counter()-st)

plt.plot(sizes,times,'o-'); plt.show()