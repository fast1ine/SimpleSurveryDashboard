# 설문 분석 콘솔 (Survey Dashboard)

`csv_input/` 폴더에 넣은 설문 CSV 파일을 **Pandas**로 집계해 웹 대시보드로 보여주는
단일 페이지 FastAPI 앱입니다. 파이썬 학습자료 14·15(Pandas)의 핵심 기법
(`read_csv`, `pd.concat`, `Series.value_counts`, `nunique`)을 실제 서비스 형태로 활용합니다.

## 실행 방법

```bash
bash server_start.sh   # 서버 시작 (venv 없으면 자동 생성 + 의존성 설치)
bash server_stop.sh    # 서버 종료
```

시작 후 브라우저에서 접속: **http://127.0.0.1:8100/admin/survey**

- 포트는 환경변수로 변경 가능: `PORT=9000 bash server_start.sh`
- 로그: `logs/server.log` · PID: `run/uvicorn.pid`

## 사용 방법

1. 설문 CSV 파일을 `csv_input/` 폴더에 넣는다 (여러 개 가능).
2. 페이지를 새로고침하면 즉시 반영된다 — 매 요청마다 다시 읽는다.

CSV 형식 (UTF-8, 엑셀 BOM 허용):

| 학교 | 선호 남자 배우 | 선호 여자 배우 | 선호 캐릭터 |
|------|---------------|---------------|-------------|
| 중산고등학교 | 톰 크루즈 | 박보영 | 아리 |

## 페이지 구성

- **KPI 카드** — 총 응답 수, 참여 학교 수, 최다 득표 남자 배우·캐릭터
- **학교별 응답 수** — 상위 10개, 가로 막대 차트
- **인기 순위** — 남자 배우 / 여자 배우 / 캐릭터 각 상위 8개
- **읽은 CSV 파일** — 파일명과 행 수 목록

## 프로젝트 구조

```
survey-dashboard/
├── app/
│   ├── main.py          # FastAPI 진입점 — 라우팅 (로그인 없음, 페이지 1개)
│   ├── analysis.py      # Pandas 집계 로직 (read_csv → concat → value_counts)
│   ├── templates/       # Jinja2 템플릿 (base.html, survey.html)
│   └── static/          # 스타일시트 + Pretendard 폰트
├── csv_input/           # 설문 CSV를 여기에 넣는다 (git에는 올라가지 않음)
├── requirements.txt     # fastapi, uvicorn, jinja2, pandas
├── server_start.sh      # 서버 시작 스크립트
└── server_stop.sh       # 서버 종료 스크립트
```

## 기술 스택

- **FastAPI + uvicorn** — 웹 서버 (서버 사이드 렌더링, JS 없음)
- **Pandas** — CSV 읽기·결합·빈도 집계
- **Jinja2** — HTML 템플릿
- 디자인은 photobooth-backend의 StyleSeed 디자인 락(accent `#3182F6`,
  soft radius, Pretendard)을 그대로 따른다.
