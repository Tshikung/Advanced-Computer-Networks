"""UCU log analyser: a SIMULATION of IDS/IPS logic on sample data.
It reads made-up traffic records; it does not capture or block real traffic.
Run: python ucu_ids.py   (standard library only)"""
import csv, random, sqlite3, statistics
from datetime import datetime, timedelta

random.seed(7)                      # same sample data on every run
START = datetime(2026, 12, 31, 9, 0, 0)

def make_sample(path="sample_logs.csv"):
    rows = []
    def add(sec, src, dst, port, action, size):
        t = START + timedelta(seconds=sec)
        rows.append([t.isoformat(), src, dst, port, action, size])
    users = [f"10.{c}.{v}.11" for c in (1, 2, 3) for v in (10, 20, 30)]
    for _ in range(300):            # normal web and DNS traffic
        add(random.randint(0, 3600), random.choice(users), "10.1.60.10",
            random.choice([80, 443, 53]), "permit", random.randint(500, 5000))
    for i, port in enumerate(range(20, 40)):     # port scan
        add(600 + i, "10.1.30.13", "10.1.60.10", port, "deny", 60)
    for i in range(8):                           # repeated SSH attempts
        add(1200 + i * 3, "10.2.50.12", "10.1.60.20", 22, "deny", 120)
    for i in range(3):                           # guest probing admin
        add(1800 + i, "10.3.70.11", "10.1.10.11", 445, "deny", 60)
    for i in range(40):                          # unusually large transfer
        add(2400 + i, "10.1.40.11", "10.1.60.10", 443, "permit", 900000)
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["time", "src", "dst", "port", "action", "bytes"])
        w.writerows(sorted(rows))
    return path

def load(path):
    db = sqlite3.connect("ucu_ids.db")
    db.executescript("""
      DROP TABLE IF EXISTS logs; DROP TABLE IF EXISTS alerts;
      CREATE TABLE logs(time TEXT, src TEXT, dst TEXT, port INT, action TEXT, bytes INT);
      CREATE TABLE alerts(method TEXT, rule TEXT, src TEXT, evidence TEXT,
                          severity TEXT, response TEXT);""")
    with open(path) as f:
        db.executemany("INSERT INTO logs VALUES(:time,:src,:dst,:port,:action,:bytes)",
                       csv.DictReader(f))
    return db

def alert(db, *values):
    db.execute("INSERT INTO alerts VALUES(?,?,?,?,?,?)", values)

def signature_rules(db):
    # Port scan: 10+ different ports on one target within the same minute
    for src, n in db.execute("""SELECT src, COUNT(DISTINCT port) FROM logs
            GROUP BY src, dst, substr(time,1,16) HAVING COUNT(DISTINCT port) >= 10""").fetchall():
        alert(db, "signature", "port scan", src, f"{n} ports in one minute",
              "High", "block source")
    # Brute force: 5+ denied SSH attempts within the same minute
    for src, n in db.execute("""SELECT src, COUNT(*) FROM logs
            WHERE port = 22 AND action = 'deny'
            GROUP BY src, dst, substr(time,1,16) HAVING COUNT(*) >= 5""").fetchall():
        alert(db, "signature", "SSH brute force", src, f"{n} denied attempts",
              "High", "block source")
    # Policy: guest VLAN (70) trying to reach internal addresses
    for src, n in db.execute("""SELECT src, COUNT(*) FROM logs
            WHERE src LIKE '10.%.70.%' AND dst LIKE '10.%' AND action = 'deny'
            GROUP BY src""").fetchall():
        alert(db, "signature", "guest to internal", src, f"{n} denied packets",
              "Low", "log only")

def anomaly_rule(db):
    # Compare each source's total bytes with the median. The median and MAD are
    # used because one huge sender would distort an ordinary average.
    totals = dict(db.execute("SELECT src, SUM(bytes) FROM logs GROUP BY src").fetchall())
    median = statistics.median(totals.values())
    mad = statistics.median(abs(v - median) for v in totals.values())
    limit = median + 10 * mad
    for src, total in totals.items():
        if total > limit:
            alert(db, "anomaly", "unusual data volume", src,
                  f"{total:,} bytes (limit {limit:,.0f})",
                  "Medium", "quarantine VLAN 999 and investigate")

if __name__ == "__main__":
    db = load(make_sample())
    signature_rules(db)
    anomaly_rule(db)
    db.commit()
    count = db.execute("SELECT COUNT(*) FROM logs").fetchone()[0]
    print(f"Analysed {count} sample records (simulation)\n")
    for method, rule, src, ev, sev, resp in db.execute("SELECT * FROM alerts"):
        print(f"[{sev:6}] {method:9} | {rule:19} | {src:12} | {ev} -> {resp}")