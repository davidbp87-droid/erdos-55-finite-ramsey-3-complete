import itertools,sys,random,subprocess,os
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
from scipy.sparse import lil_matrix,csr_matrix
random.seed(20261226)
def bad(A,r,M):
    if os.path.exists("./adv"):
        out=subprocess.run(["./adv",str(r),str(M),"200000"]+[str(a) for a in A],capture_output=True,text=True).stdout.strip().splitlines()
        res=[]
        for line in out:
            col,x=line.split();res.append((tuple(int(ch) for ch in col),int(x)))
        return res
    out=[]
    for col in itertools.product(range(r),repeat=len(A)-1):
        col=(0,)+col;sums=set()
        for c in range(r):
            s={0}
            for a,cc in zip(A,col):
                if cc==c: s|={x+a for x in list(s) if x+a<=M}
            sums|=s
        miss=[x for x in range(1,M+1) if x not in sums]
        if miss: out.append((col,miss[0]))
    return out
def subsets(M,x,chi,cap=3000):
    out=[]
    def rec(start,rem,cur):
        if len(out)>cap: return
        if rem==0:
            if cur: out.append(tuple(cur))
            return
        for a in range(start,M+1):
            if a>rem: break
            if cur and chi[a]!=chi[cur[0]]: continue
            cur.append(a);rec(a+1,rem-a,cur);cur.pop()
    rec(1,x,[]);return out
def feasible(M,r,k,iters=80):
    cuts=[]
    for it in range(iters):
        naux=sum(len(c) for c in cuts);n=M+naux
        rows=[];lb=[];ub=[]
        def addrow(entries,lo,hi):
            rows.append(entries);lb.append(lo);ub.append(hi)
        addrow([(0,1)],1,1); addrow([(a,1) for a in range(M)],0,k)
        idx=M
        for cut in cuts:
            addrow([(idx+j,1) for j in range(len(cut))],1,np.inf)
            for S in cut:
                for a in S: addrow([(idx,1),(a-1,-1)],-np.inf,0)
                idx+=1
        mat=lil_matrix((len(rows),n))
        for i,entries in enumerate(rows):
            for j,v in entries: mat[i,j]=v
        res=milp(np.zeros(n),integrality=np.ones(n),bounds=Bounds(0,1),
                 constraints=LinearConstraint(csr_matrix(mat),lb,ub),options={'time_limit':300})
        if res.status==2:  # HiGHS/scipy status 2 = proven infeasible ONLY
            print(f"INFEASIBLE M={M} r={r} k={k} iter={it} cuts={len(cuts)} aux={naux} status=2",flush=True);return None
        if res.status!=0 or res.x is None:
            # A time/iteration limit (status 1) or any other non-optimal
            # status is UNKNOWN, never infeasibility. (Correction
            # 2026-12-27: the previous version treated every non-success,
            # including a solver time limit, as infeasible.)
            print(f"UNKNOWN M={M} r={r} k={k} iter={it} cuts={len(cuts)} aux={naux} status={res.status} message={res.message}",flush=True);return 'UNKNOWN'
        A=[a+1 for a in range(M) if res.x[a]>0.5]
        b=bad(A,r,M)
        print(f"iter={it} A={A} bad={len(b)} cuts={len(cuts)}",flush=True)
        if not b:
            print(f"FEASIBLE M={M} r={r} k={k} A={A}",flush=True);return A
        random.shuffle(b); added=0
        for col,x in b[:30]:
            base={a:cc for a,cc in zip(A,col)}
            exts=[]
            for trial in range(8):
                exts.append({a:base.get(a,random.randrange(r)) for a in range(1,M+1)})
            exts.append({a:base.get(a,a%r) for a in range(1,M+1)})
            exts.append({a:base.get(a,0) for a in range(1,M+1)})
            for chi in exts:
                cut=subsets(M,x,chi)
                if cut and len(cut)<=3000:
                    cuts.append(cut);added+=1
        print(f"  added {added} cuts",flush=True)
    print("UNKNOWN MAXITER");return 'UNKNOWN'
if __name__=='__main__':
    feasible(int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]))
