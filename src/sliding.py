from collections import defaultdict, deque
from datetime import timedelta

def sliding_bursts(events, threshold=10):
    """events: (ip, datetime) pairs for failed passwords only."""
    recent = defaultdict(deque)
    flagged = {}
    for ip, t in sorted(events, key=lambda e: e[1]):
        q = recent[ip]
        q.append(t)
        while t - q[0] >= timedelta(hours=1):
            q.popleft()
        if len(q) >= threshold:
            flagged.setdefault(ip, t)
    return flagged