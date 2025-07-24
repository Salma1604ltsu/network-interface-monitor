import psutil
import time

# Threshold values
CPU_THRESHOLD = 85        # in %
NET_THRESHOLD_MBPS = 10   # in Megabytes per second

# Alert function
def send_alert(msg):
    print(f"⚠️ ALERT: {msg}")

def monitor_system():
    print(" Starting Threshold-Based Monitoring...\n")
    old_sent = psutil.net_io_counters().bytes_sent
    old_recv = psutil.net_io_counters().bytes_recv

    while True:
        # CPU Monitoring
        cpu_usage = psutil.cpu_percent(interval=1)
        if cpu_usage > CPU_THRESHOLD:
            send_alert(f"High CPU Usage: {cpu_usage}%")

        # Network Bandwidth Monitoring
        new_sent = psutil.net_io_counters().bytes_sent
        new_recv = psutil.net_io_counters().bytes_recv

        sent_speed = (new_sent - old_sent) / (1024 * 1024)  # MBps
        recv_speed = (new_recv - old_recv) / (1024 * 1024)  # MBps
        total_speed = sent_speed + recv_speed

        if total_speed > NET_THRESHOLD_MBPS:
            send_alert(f"High Bandwidth Usage: {round(total_speed, 2)} MBps")

        # Update counters
        old_sent = new_sent
        old_recv = new_recv

        time.sleep(5)  # Check every 5 seconds

if __name__ == "__main__":
    monitor_system()
