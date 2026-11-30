# Network Interface Monitor

A Python command-line tool that prints alerts when CPU usage or aggregate network activity crosses a threshold. It provides a quick way to spot unusual activity on a workstation or lab machine and decide when to investigate further.

## Features

- Samples system-wide CPU utilization with `psutil` and alerts above 85%.
- Compares total bytes sent and received across network interfaces between samples.
- Prints a network alert when the combined change exceeds 10 MiB per sample.
- Repeats checks continuously until stopped.

## Setup and usage

Requires Python 3 and `psutil`. From the repository folder, run:

```bash
python -m pip install psutil
python network-interface-monitor.py
```

Leave the script running while you observe the machine. Press **Ctrl+C** to stop. To tune the thresholds, edit `CPU_THRESHOLD` and `NET_THRESHOLD_MBPS` near the top of [the script](network-interface-monitor.py).

## Example terminal output

Illustrative output when both thresholds are crossed:

```text
Starting Threshold-Based Monitoring...

⚠️ ALERT: High CPU Usage: 92.4%
⚠️ ALERT: High Bandwidth Usage: 14.25 MBps
```

The current implementation prints `MBps`, but it measures MiB transferred **between samples**. Each loop includes a one-second CPU measurement and a five-second pause. Interpret the number as a transfer volume for that interval.

## Security relevance

During endpoint triage, a CPU or traffic spike can help narrow down when to review process activity or system logs. Routine tasks such as updates and file transfers can trigger the same alerts. Network measurements are aggregated across interfaces, so additional telemetry is needed to identify the source.

## Resume summary

Built a Python monitoring utility with `psutil` that samples host CPU utilization and network I/O counters, then prints threshold-based alerts to support endpoint troubleshooting and triage.
