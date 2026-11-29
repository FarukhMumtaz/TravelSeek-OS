#!/bin/bash
echo "Starting TravelSeek..."

if ! pgrep -x "ollama" > /dev/null; then 
    echo "Starting AI Engine..."
    ollama serve > /dev/null 2>&1 & 
    sleep 2
fi

killall busybox 2>/dev/null
chmod +x web/cgi-bin/*.cgi
busybox httpd -p 8080 -h web -f &

echo "✅ Live at http://localhost:8080"
wait
