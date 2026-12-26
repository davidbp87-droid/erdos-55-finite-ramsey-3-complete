
import itertools
R=3
def cover(A):
    worst=10**9;bad=None
    for col in itertools.product(range(R),repeat=len(A)-1):
        col=(0,)+col;sums=set()
        for c in range(R):
            s={0}
            for a,cc in zip(A,col):
                if cc==c: s|={x+a for x in list(s)}
            sums|=s
        m=0
        while m+1 in sums: m+=1
        if m<worst: worst,bad=m,col
    return worst,bad
def exact_a(M):
    for k in range(1,M+1):
        for A in itertools.combinations(range(1,M+1),k):
            if 1 in A and cover(list(A))[0]>=M: return k,A
    return None,None
# interval witnesses (independent of cover.c / CEGAR), k<=12 in pure Python
for k in range(1,13):
    got=cover(list(range(1,k+1)))[0]; print("interval",k,got); assert got==k
# brute-force exact a_3(M) for M<=10 (all A subsets of [1..M])
for M in range(1,11):
    k,A=exact_a(M); print("a3",M,k,A); assert k==M
# negative controls
assert cover([1,2,3,4])[0]==4
assert cover([2,3,4])[0]==0
print("VERIFY PASS")
