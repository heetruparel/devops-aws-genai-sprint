#!/bin/bash

# Flag capture karo (jaise -explain)
FLAG=$1
LOG_FILE="system_health.log"
TIMESTAMP=$(date "+%Y-%m-%d %H:%M:%S")

# 1. CPU Usage nikalna (macOS top command se user + sys CPU load)
CPU_USAGE=$(top -l 1 | grep "CPU usage" | awk '{print int($3 + $5)}')

# 2. Disk Usage nikalna (Root '/' partition ka percentage)
DISK_USAGE=$(df -h / | awk 'NR==2 {print $5}' | tr -d '%')

# 3. RAM Usage nikalna (macOS vm_stat se active + wired pages)
PAGES_ACTIVE=$(vm_stat | grep "Pages active" | awk '{print $3}' | tr -d '.')
PAGES_WIRED=$(vm_stat | grep "Pages wired down" | awk '{print $4}' | tr -d '.')
TOTAL_RAM_MB=$(sysctl -n hw.memsize | awk '{print int($1 / 1024 / 1024)}')
USED_RAM_MB=$(( (PAGES_ACTIVE + PAGES_WIRED) * 4096 / 1024 / 1024 ))
RAM_USAGE=$(( USED_RAM_MB * 100 / TOTAL_RAM_MB ))

# Output format taiyar karo
REPORT="[$TIMESTAMP] CPU: ${CPU_USAGE}% | RAM: ${RAM_USAGE}% | Disk: ${DISK_USAGE}%"

# Screen par print karo aur log file mein append (>>) karo
echo "$REPORT"
echo "$REPORT" >> "$LOG_FILE"

# 4. -explain flag check karo (80% threshold)
if [ "$FLAG" == "-explain" ]; then
    echo "--- Diagnostic Explanation ---"
    ALERT=0

    if [ "$CPU_USAGE" -gt 80 ]; then
        echo "WARNING [CPU ${CPU_USAGE}%]: Processor load high hai. Heavy apps ya 
background processes check karo (Activity Monitor / ps aux)."
        ALERT=1
    fi

    if [ "$RAM_USAGE" -gt 80 ]; then
        echo "WARNING [RAM ${RAM_USAGE}%]: Memory almost full hai. Unused browser tabs ya 
Docker/heavy apps band karo."
        ALERT=1
    fi

    if [ "$DISK_USAGE" -gt 80 ]; then
        echo "WARNING [Disk ${DISK_USAGE}%]: Storage 80% cross kar chuka hai. Logs, 
cache, ya unused files clean karo."
        ALERT=1
    fi

    if [ "$ALERT" -eq 0 ]; then
        echo "ALL GOOD: CPU, RAM, aur Disk teeno 80% safe limit ke andar hain!"
    fi
fi
