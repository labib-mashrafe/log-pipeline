from collections import Counter
from datetime import datetime, timedelta

from src.sliding import sliding_bursts

IP = "203.0.113.5"

def burst(start, count):
    return [(IP, start + timedelta(seconds=i)) for i in range(count)]

def test_split_burst_is_caught():
    events = (burst(datetime(2025, 12, 10, 8, 59), 8)
              + burst(datetime(2025, 12, 10, 9, 1), 8))

    hourly = Counter((ip, t.hour) for ip, t in events)
    assert max(hourly.values()) == 8

    # Rolling hour: caught
    assert IP in sliding_bursts(events)

def test_far_apart_bursts_are_not_combined():
    events = (burst(datetime(2025, 12, 10, 7, 0), 8)
              + burst(datetime(2025, 12, 10, 9, 0), 8))
    assert IP not in sliding_bursts(events)