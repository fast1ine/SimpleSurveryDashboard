#!/usr/bin/env bash
# 서버 종료 스크립트 — graceful 종료 후 PID 파일 정리
set -euo pipefail
cd "$(dirname "$0")"

PID_FILE="run/uvicorn.pid"

if [ ! -f "$PID_FILE" ]; then
    echo "[정보] PID 파일 없음 — 실행 중 아님"
    exit 0
fi

PID="$(cat "$PID_FILE")"
if ! kill -0 "$PID" 2>/dev/null; then
    echo "[정보] PID $PID 프로세스 없음 — PID 파일만 정리"
    rm -f "$PID_FILE"
    exit 0
fi

kill -TERM "$PID"
for _ in $(seq 1 15); do
    kill -0 "$PID" 2>/dev/null || break
    sleep 1
done
if kill -0 "$PID" 2>/dev/null; then
    echo "[경고] 15초 내 미종료 — 강제 종료(SIGKILL)"
    kill -KILL "$PID"
fi
rm -f "$PID_FILE"
echo "[OK] 서버 종료됨"
