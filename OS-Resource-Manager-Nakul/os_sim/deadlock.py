def _need(allocation, maximum):
    if len(allocation) != len(maximum): raise ValueError("Matrix row counts must match.")
    return [[m-a for a,m in zip(ar,mr)] for ar,mr in zip(allocation,maximum)]

def bankers_safety(allocation, maximum, available):
    need = _need(allocation, maximum)
    work = list(available); finish = [False]*len(allocation); sequence=[]
    changed=True
    while changed:
        changed=False
        for i in range(len(allocation)):
            if not finish[i] and all(need[i][j] <= work[j] for j in range(len(work))):
                work=[work[j]+allocation[i][j] for j in range(len(work))]
                finish[i]=True; sequence.append(f"P{i}"); changed=True
    return {"safe": all(finish), "safe_sequence": sequence if all(finish) else None,
            "unfinished_processes": [f"P{i}" for i,x in enumerate(finish) if not x]}

def detect_deadlock(allocation, request, available):
    if len(allocation) != len(request): raise ValueError("Matrix row counts must match.")
    work=list(available)
    finish=[not any(row) for row in allocation]
    changed=True
    while changed:
        changed=False
        for i, req in enumerate(request):
            if not finish[i] and all(req[j] <= work[j] for j in range(len(work))):
                work=[work[j]+allocation[i][j] for j in range(len(work))]
                finish[i]=True; changed=True
    return {"deadlock": any(not x for x in finish),
            "deadlocked_processes": [f"P{i}" for i,x in enumerate(finish) if not x]}
