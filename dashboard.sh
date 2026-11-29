#!/bin/bash
while true; do
    clear
    echo "=================================================="
    echo "          TravelSeek - OS Dashboard               "
    echo "=================================================="
    if [ -f "db/site.db" ]; then
        DB_SIZE=$(du -h db/site.db | cut -f1)
        DOC_COUNT=$(sqlite3 db/site.db "SELECT count(*) FROM pages;" 2>/dev/null)
        echo "📁 DB Size: $DB_SIZE | 📄 Documents: $DOC_COUNT"
    fi
    echo "--------------------------------------------------"
    echo "⚙️ Processes:"
    if pgrep -x "ollama" > /dev/null; then
        echo "   [RUNNING] Ollama AI ($(ps -o rss= -C ollama | awk '{sum+=$1} END {print sum/1024}') MB)"
    else
        echo "   [STOPPED] Ollama AI"
    fi
    pgrep -x "busybox" > /dev/null && echo "   [RUNNING] busybox httpd" || echo "   [STOPPED] busybox httpd"
    echo "--------------------------------------------------"
    echo "🖥️ Memory Usage:"
    free -h | grep -E "Mem|Swap"
    echo "--------------------------------------------------"
    echo "🔥 Top 3 CPU Processes:"
    ps -eo comm,%cpu --sort=-%cpu | head -n 4
    echo "=================================================="
    sleep 3
done
