"""Aggregate local traffic rates and CPU threshold notifications."""
import time
import psutil

CPU_THRESHOLD = 85
NET_THRESHOLD_MBPS = 10  # MiB/s


def rate(previous, current, elapsed):
    if elapsed <= 0 or any(b < a for a, b in zip(previous, current)):
        return None
    return (sum(current) - sum(previous)) / (1024 ** 2 * elapsed)


def sample():
    counters = psutil.net_io_counters()
    return (counters.bytes_sent, counters.bytes_recv), time.monotonic()


def monitor_system():
    print("Starting Threshold-Based Monitoring...")
    previous, start = sample()
    while True:
        usage = psutil.cpu_percent(interval=5)
        current, end = sample()
        speed = rate(previous, current, end - start)
        if usage > CPU_THRESHOLD:
            print(f"⚠️ ALERT: High CPU Usage: {usage}%")
        if speed is not None and speed > NET_THRESHOLD_MBPS:
            print(f"⚠️ ALERT: High Bandwidth Usage: {speed:.2f} MiB/s")
        previous, start = current, end


if __name__ == "__main__":
    try:
        monitor_system()
    except KeyboardInterrupt:
        print("Monitoring stopped.")
