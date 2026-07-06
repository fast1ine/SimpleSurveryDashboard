#!/usr/bin/env bash
# 서버 기동 스크립트 — 이 프로젝트의 유일한 실행 진입점
set -euo pipefail
cd "$(dirname "$0")"

HOST="${HOST:-127.0.0.1}"
PORT="${PORT:-8100}"

# 1) venv: 프로젝트 전용 파이썬 환경. 없으면 만들고 의존성 설치.
if [ ! -d venv ]; then
    echo "[설정] venv 생성 + 의존성 설치 중..."
    python3 -m venv venv
    ./venv/bin/pip install -r requirements.txt
fi

mkdir -p logs run csv_input
PID_FILE="run/uvicorn.pid"
LOG_FILE="logs/server.log"

# 중복 기동 방지
if [ -f "$PID_FILE" ] && kill -0 "$(cat "$PID_FILE")" 2>/dev/null; then
    echo "[오류] 이미 실행 중 (PID $(cat "$PID_FILE")). 먼저: bash server_stop.sh"
    exit 1
fi

# 2) uvicorn 백그라운드 기동 + PID 기록
./venv/bin/uvicorn app.main:app --host "$HOST" --port "$PORT" >>"$LOG_FILE" 2>&1 &
echo $! > "$PID_FILE"

sleep 1
if ! kill -0 "$(cat "$PID_FILE")" 2>/dev/null; then
    echo "[오류] 기동 실패. 로그 확인: $LOG_FILE"
    exit 1
fi

echo "[OK] 서버 기동됨 (PID $(cat "$PID_FILE"))"
echo "  페이지: http://$HOST:$PORT/admin/survey"
echo "  로그:   $LOG_FILE"
echo "  종료:   bash server_stop.sh"
