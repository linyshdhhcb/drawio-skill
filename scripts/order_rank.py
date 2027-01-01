"""Order a movable rank against a fixed rank. Input is one JSON object."""
import json
import sys


def plan(data):
    if not isinstance(data, dict) or set(data) != {"fixed", "free", "edges"}:
        raise ValueError("Expected fixed, free and edges")
    fixed, free, edges = (data[k] for k in ("fixed", "free", "edges"))
    for rank, limit in ((fixed, 64), (free, 12)):
        if not isinstance(rank, list) or not 1 <= len(rank) <= limit:
            raise ValueError(f"Rank size must be 1..{limit}")
        if any(not isinstance(v, str) or not v.strip() or len(v) > 64
               or not v.isprintable() for v in rank):
            raise ValueError("Use short printable node IDs")
    if len(set(fixed + free)) != len(fixed + free):
        raise ValueError("Node IDs must be unique")
    if not isinstance(edges, list) or len(edges) > 768:
        raise ValueError("Expected up to 768 edges")
    parents = {v: set() for v in free}
    for pair in edges:
        if not isinstance(pair, list) or len(pair) != 2 or pair[0] not in fixed or pair[1] not in free:
            raise ValueError("Each edge must join a fixed ID to a free ID")
        u, v = pair
        parents[v].add(fixed.index(u))

    # When a precedes b, only inversions of their distinct parents cross.
    cost = [[sum(i > j for i in parents[a] for j in parents[b])
             for b in free] for a in free]
    ids = range(len(free))
    before = sum(cost[i][j] for j in ids for i in range(j))
    # Append one final node to each subset. Ties prefer fewer changes.
    best = [(0, 0, ())]
    for mask in range(1, 1 << len(free)):
        options = []
        for j in ids:
            if mask & (1 << j):
                score, edits, order = best[mask ^ (1 << j)]
                options.append((score + sum(cost[i][j] for i in order),
                                edits + sum(i > j for i in order), order + (j,)))
        best.append(min(options))
    after, _, order = best[-1]
    return {"before": before, "after": after, "free": [free[i] for i in order]}


if __name__ == "__main__":
    try:
        raw = sys.stdin.buffer.read(65537)
        if len(raw) > 65536:
            raise ValueError("Input exceeds 64 KiB")
        print(json.dumps(plan(json.loads(raw.decode("utf-8-sig")))))
    except (ValueError, RecursionError) as exc:
        sys.exit(f"Invalid layout input: {exc}")
