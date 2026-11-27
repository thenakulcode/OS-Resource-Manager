def _result(order, head):
    movement = 0; current = head
    for track in order:
        movement += abs(track-current); current = track
    return {"service_order": order, "total_head_movement": movement}

def _validate(requests, head, disk_size=None):
    if head < 0 or (disk_size is not None and head >= disk_size):
        raise ValueError("Invalid initial head position.")
    if any(x < 0 or (disk_size is not None and x >= disk_size) for x in requests):
        raise ValueError("Invalid disk track request.")

def fcfs_disk(requests, head):
    _validate(requests, head); return _result(list(requests), head)

def sstf(requests, head):
    _validate(requests, head)
    pending = list(requests); order=[]; current=head
    while pending:
        nxt=min(pending, key=lambda x: abs(x-current))
        order.append(nxt); pending.remove(nxt); current=nxt
    return _result(order, head)

def scan(requests, head, disk_size, direction="high"):
    _validate(requests, head, disk_size)
    lower=sorted(x for x in requests if x < head)
    higher=sorted(x for x in requests if x >= head)
    if direction == "high":
        order=higher + ([disk_size-1] if lower else []) + lower[::-1]
    elif direction == "low":
        order=lower[::-1] + ([0] if higher else []) + higher
    else: raise ValueError("direction must be 'high' or 'low'")
    return _result(order, head)

def c_scan(requests, head, disk_size, direction="high"):
    _validate(requests, head, disk_size)
    lower=sorted(x for x in requests if x < head)
    higher=sorted(x for x in requests if x >= head)
    if direction == "high":
        order=higher + ([disk_size-1, 0] if lower else []) + lower
    elif direction == "low":
        order=lower[::-1] + ([0, disk_size-1] if higher else []) + higher[::-1]
    else: raise ValueError("direction must be 'high' or 'low'")
    return _result(order, head)
