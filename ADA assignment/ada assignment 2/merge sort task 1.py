# Task 1: Merge Sort

import time, random, matplotlib.pyplot as plt

def merge_sort(arr):
    if len(arr) <= 1: return arr
    mid = len(arr)//2
    return merge(merge_sort(arr[:mid]), merge_sort(arr[mid:]))

def merge(l, r):
    res=[]; i=j=0
    while i<len(l) and j<len(r):
        if l[i]<r[j]: res.append(l[i]); i+=1
        else: res.append(r[j]); j+=1
    return res + l[i:] + r[j:]

sizes=[100,200,300,400,500,600,700]; times=[]
for s in sizes:
    arr=[random.randint(1,1000) for _ in range(s)]
    st=time.time(); merge_sort(arr); times.append(time.time()-st)

plt.plot(sizes,times,'o-'); plt.show()