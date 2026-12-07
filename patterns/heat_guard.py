"""
Thermal guard for overnight local jobs on macOS. Generic starter.

Reads `pmset -g therm` and waits while the CPU speed limit is below a floor.
Check the output format on your machine first, it can vary by macOS version.
"""
import re, subprocess, time

def cpu_speed_limit() -> int:
    out = subprocess.run(["pmset", "-g", "therm"], capture_output=True, text=True).stdout
    m = re.search(r"CPU_Speed_Limit\s*=\s*(\d+)", out)
    return int(m.group(1)) if m else 100   # no warning line means no throttling

def wait_until_cool(floor=90, poll_s=30, max_wait_s=3600) -> bool:
    waited = 0
    while cpu_speed_limit() < floor:
        if waited >= max_wait_s:
            return False
        time.sleep(poll_s)
        waited += poll_s
    return True

def run_guarded(jobs, floor=90):
    """jobs: iterable of zero-argument callables. Checks heat before each job."""
    for job in jobs:
        if not wait_until_cool(floor):
            print("Too hot for too long, stopping the queue.")
            return
        job()
