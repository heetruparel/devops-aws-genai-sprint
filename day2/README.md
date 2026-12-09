# Day 2: Bash Shell Scripting & Python Log Parsing

## Overview
Built a macOS-compatible system health monitoring CLI tool in Bash along with warmup 
automation scripts in Bash and Python.

## Scripts Included
1. `health_monitor.sh` — Monitors live CPU, RAM, and Disk usage, logs historical metrics 
to `system_health.log`, and accepts an `-explain` flag to print human-readable diagnostic 
warnings if any resource crosses 80%.
2. `check_dir.sh` — Validates directory existence and returns standard Unix exit codes 
(`0` / `1`).
3. `count_errors.py` — Parses server log files and counts `ERROR` occurrences using 
Python file handling.

## Usage & Sample Output
```bash
chmod +x health_monitor.sh
./health_monitor.sh -explain


[2026-12-09 06:11:00] CPU: 14% | RAM: 62% | Disk: 45%
--- Diagnostic Explanation ---
ALL GOOD: CPU, RAM, aur Disk teeno 80% safe limit ke andar hain!
