def _validate(processes):
    if not processes:
        raise ValueError("At least one process is required.")
    for p in processes:
        if p["arrival"] < 0 or p["burst"] <= 0:
            raise ValueError("Arrival must be >= 0 and burst must be > 0.")

def _metrics(processes, completion, gantt):
    rows = []
    for p in processes:
        pid = p["pid"]
        turnaround = completion[pid] - p["arrival"]
        waiting = turnaround - p["burst"]
        rows.append({"pid": pid, "completion": completion[pid],
                     "turnaround": turnaround, "waiting": waiting})
    return {"gantt": gantt, "process_metrics": rows,
            "average_waiting": round(sum(x["waiting"] for x in rows)/len(rows), 2),
            "average_turnaround": round(sum(x["turnaround"] for x in rows)/len(rows), 2)}

def fcfs(processes):
    _validate(processes)
    time, completion, gantt = 0, {}, []
    for p in sorted(processes, key=lambda x: (x["arrival"], x["pid"])):
        start = max(time, p["arrival"])
        if start > time: gantt.append(("IDLE", time, start))
        end = start + p["burst"]
        gantt.append((p["pid"], start, end)); completion[p["pid"]] = end; time = end
    return _metrics(processes, completion, gantt)

def sjf(processes):
    _validate(processes)
    pending = list(processes); time = 0; completion = {}; gantt = []
    while pending:
        ready = [p for p in pending if p["arrival"] <= time]
        if not ready:
            nxt = min(p["arrival"] for p in pending)
            gantt.append(("IDLE", time, nxt)); time = nxt; continue
        p = min(ready, key=lambda x: (x["burst"], x["arrival"], x["pid"]))
        end = time + p["burst"]
        gantt.append((p["pid"], time, end)); completion[p["pid"]] = end
        time = end; pending.remove(p)
    return _metrics(processes, completion, gantt)

def priority_scheduling(processes):
    _validate(processes)
    pending = list(processes); time = 0; completion = {}; gantt = []
    while pending:
        ready = [p for p in pending if p["arrival"] <= time]
        if not ready:
            nxt = min(p["arrival"] for p in pending)
            gantt.append(("IDLE", time, nxt)); time = nxt; continue
        p = min(ready, key=lambda x: (x["priority"], x["arrival"], x["pid"]))
        end = time + p["burst"]
        gantt.append((p["pid"], time, end)); completion[p["pid"]] = end
        time = end; pending.remove(p)
    return _metrics(processes, completion, gantt)

def round_robin(processes, quantum):
    _validate(processes)
    if quantum <= 0: raise ValueError("Time quantum must be > 0.")
    ordered = sorted(processes, key=lambda x: (x["arrival"], x["pid"]))
    remaining = {p["pid"]: p["burst"] for p in ordered}
    completion, gantt, queue = {}, [], []
    time, i = 0, 0
    while len(completion) < len(ordered):
        while i < len(ordered) and ordered[i]["arrival"] <= time:
            queue.append(ordered[i]); i += 1
        if not queue:
            nxt = ordered[i]["arrival"]
            gantt.append(("IDLE", time, nxt)); time = nxt; continue
        p = queue.pop(0); start = time
        run = min(quantum, remaining[p["pid"]]); time += run
        remaining[p["pid"]] -= run; gantt.append((p["pid"], start, time))
        while i < len(ordered) and ordered[i]["arrival"] <= time:
            queue.append(ordered[i]); i += 1
        if remaining[p["pid"]] > 0: queue.append(p)
        else: completion[p["pid"]] = time
    return _metrics(processes, completion, gantt)
