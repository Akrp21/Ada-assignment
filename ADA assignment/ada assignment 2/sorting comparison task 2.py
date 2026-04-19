# Task 2: Sorting Comparison

import time, random, matplotlib.pyplot as plt

def bubble_sort(a):
    a=a[:]; n=len(a)
    for i in range(n):
        for j in range(0,n-i-1):
            if a[j]>a[j+1]: a[j],a[j+1]=a[j+1],a[j]
    return a

def merge_sort(a):
    if len(a)<=1: return a
    m=len(a)//2
    return merge(merge_sort(a[:m]),merge_sort(a[m:]))

def merge(l,r):
    res=[]; i=j=0
    while i<len(l) and j<len(r):
        if l[i]<r[j]: res.append(l[i]); i+=1
        else: res.append(r[j]); j+=1
    return res+l[i:]+r[j:]

def quick_sort(a):
    if len(a)<=1: return a
    p=a[len(a)//2]
    return quick_sort([x for x in a if x<p]) + \
           [x for x in a if x==p] + \
           quick_sort([x for x in a if x>p])

sizes=[200,400,600,800,1000]
bt,mt,qt=[],[],[]

for s in sizes:
    arr=[random.randint(1,10000) for _ in range(s)]
    st=time.perf_counter(); bubble_sort(arr); bt.append(time.perf_counter()-st)
    st=time.perf_counter(); merge_sort(arr); mt.append(time.perf_counter()-st)
    st=time.perf_counter(); quick_sort(arr); qt.append(time.perf_counter()-st)

plt.plot(sizes,bt,'o-',label='Bubble')
plt.plot(sizes,mt,'o-',label='Merge')
plt.plot(sizes,qt,'o-',label='Quick')
plt.legend(); plt.show()