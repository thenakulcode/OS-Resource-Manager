def _allocate(blocks, processes, strategy):
    remaining = list(blocks)
    allocation = [-1] * len(processes)
    for i, size in enumerate(processes):
        candidates = [j for j, space in enumerate(remaining) if space >= size]
        if not candidates: continue
        if strategy == "first": j = candidates[0]
        elif strategy == "best": j = min(candidates, key=lambda k: remaining[k])
        else: j = max(candidates, key=lambda k: remaining[k])
        allocation[i] = j
        remaining[j] -= size
    return {"allocation": allocation, "remaining_block_sizes": remaining}
def first_fit(blocks, processes): return _allocate(blocks, processes, "first")
def best_fit(blocks, processes): return _allocate(blocks, processes, "best")
def worst_fit(blocks, processes): return _allocate(blocks, processes, "worst")
