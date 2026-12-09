#!/bin/bash
cd /d/niti
while true; do
  if ! curl -s -m 3 http://127.0.0.1:7860/health > /dev/null 2>&1; then
    echo "$(date): backend down, restarting..."
    nohup python -m uvicorn combined_backend:app --host 0.0.0.0 --port 7860 > combined_backend.log 2>&1 &
    sleep 12
  fi
  sleep 5
done
