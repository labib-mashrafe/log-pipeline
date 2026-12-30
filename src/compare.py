import sqlite3
from datetime import datetime

from sliding import sliding_bursts

con = sqlite3.connect("data/events.db")
rows = con.execute(
    "SELECT ip, ts FROM events WHERE event = 'failed_password'"
).fetchall()
con.close()

events = [(ip, datetime.strptime(ts, "%Y-%m-%d %H:%M:%S")) for ip, ts in rows]
flagged = sliding_bursts(events)

print("Failed passwords read:", len(events))
print("IPs flagged:", len(flagged))
for ip, first in sorted(flagged.items(), key=lambda x: x[1]):
    print(ip, "crossed the threshold at", first)