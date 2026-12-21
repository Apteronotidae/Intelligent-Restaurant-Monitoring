import time
import urllib.request
import json

API_URL = "http://127.0.0.1:8000/api/telemetry"

# Operational thresholds (seconds) - matching Table 2 in the proposal
T_OCC = 15.0
T_SVC = 5.0
T_ALERT = 120.0


class TableMonitor:
    def __init__(self, table_id: str):
        self.table_id = table_id
        self.state = "KOSONG"
        self.cust_first_seen = None
        self.waiter_first_seen = None
        self.t0 = None
        self.t1 = None
        self.alert_triggered = False

    def update(self, t: float, has_customer: bool, has_waiter: bool):
        if not has_customer:
            if self.state != "KOSONG":
                wait = (self.t1 - self.t0) if self.t1 is not None else None
                print(f"[{t:4.0f}s] {self.table_id} CLOSED | t0={self.t0} t1={self.t1} W={wait}s")
            self._reset()
            return

        if self.cust_first_seen is None:
            self.cust_first_seen = t

        if self.state == "KOSONG" and (t - self.cust_first_seen) >= T_OCC:
            self.state = "TERISI-MENUNGGU"
            self.t0 = self.cust_first_seen
            print(f"[{t:4.0f}s] {self.table_id} -> TERISI-MENUNGGU (t0={self.t0:.0f}s)")

        if self.state in ("TERISI-MENUNGGU", "DILAYANI", "TERISI-SUDAH DILAYANI"):
            if has_waiter:
                if self.waiter_first_seen is None:
                    self.waiter_first_seen = t
                if (t - self.waiter_first_seen) >= T_SVC and self.state != "DILAYANI":
                    self.state = "DILAYANI"
                    if self.t1 is None:
                        self.t1 = self.waiter_first_seen
                        print(f"[{t:4.0f}s] {self.table_id} -> DILAYANI (t1={self.t1:.0f}s, W={self.t1 - self.t0:.0f}s)")
            else:
                self.waiter_first_seen = None
                if self.state == "DILAYANI":
                    self.state = "TERISI-SUDAH DILAYANI"
                    print(f"[{t:4.0f}s] {self.table_id} -> TERISI-SUDAH DILAYANI")

        if self.state == "TERISI-MENUNGGU" and (t - self.t0) > T_ALERT and not self.alert_triggered:
            self.alert_triggered = True
            print(f"[{t:4.0f}s] *** ALERT: {self.table_id} waiting > {T_ALERT:.0f}s! ***")

    def _reset(self):
        self.state = "KOSONG"
        self.cust_first_seen = None
        self.waiter_first_seen = None
        self.t0 = None
        self.t1 = None
        self.alert_triggered = False


def send_telemetry(monitors: dict, active_waiters: int, total_customers: int):
    occupied = sum(1 for m in monitors.values() if m.state != "KOSONG")
    waiting = sum(1 for m in monitors.values() if m.state == "TERISI-MENUNGGU")

    payload = {
        "occupied_tables": occupied,
        "waiting_tables": waiting,
        "active_waiters": active_waiters,
        "total_customers": total_customers,
    }

    req = urllib.request.Request(
        API_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST",
    )
    with urllib.request.urlopen(req) as resp:
        return json.loads(resp.read().decode("utf-8"))


def run_simulation(delay_sec: float = 0.2):
    monitors = {
        "Meja_1": TableMonitor("Meja_1"),
        "Meja_2": TableMonitor("Meja_2"),
        "Meja_3": TableMonitor("Meja_3"),
    }

    for t in range(0, 181):
        m1_cust = 10 <= t <= 160
        m1_waiter = (50 <= t <= 52) or (90 <= t <= 100)

        m2_cust = 20 <= t <= 170
        m2_waiter = False

        m3_cust = 40 <= t <= 150
        m3_waiter = 60 <= t <= 70

        monitors["Meja_1"].update(t, m1_cust, m1_waiter)
        monitors["Meja_2"].update(t, m2_cust, m2_waiter)
        monitors["Meja_3"].update(t, m3_cust, m3_waiter)

        total_customers = (2 if m1_cust else 0) + (3 if m2_cust else 0) + (2 if m3_cust else 0)
        active_waiters = 1 if (m1_waiter or m2_waiter or m3_waiter) else 0

        if t % 5 == 0:
            try:
                res = send_telemetry(monitors, active_waiters, total_customers)
                print(
                    f"   -> API updated | occ={res['occupied_tables']} wait={res['waiting_tables']} "
                    f"pred={res['predicted_wait_time_minutes']}m ({res['risk_level']})"
                )
            except Exception as e:
                print(f"   -> API error: {e}")

        time.sleep(delay_sec)


if __name__ == "__main__":
    run_simulation()
