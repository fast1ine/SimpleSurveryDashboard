"""FastAPI 앱 진입점.

uvicorn이 이 모듈의 `app` 객체를 로드해 요청을 라우팅한다.
페이지는 설문 분석 하나뿐 — 로그인 없이 바로 접근한다.
"""
from pathlib import Path

from fastapi import FastAPI, Request
from fastapi.responses import RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from app.analysis import build_report

BASE_DIR = Path(__file__).resolve().parent

app = FastAPI(title="Survey Dashboard")
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

templates = Jinja2Templates(directory=BASE_DIR / "templates")

# 정적 파일 캐시 무효화: 내용이 바뀌면 URL(?v=)이 바뀌어 브라우저가 새로 받는다
_static_dir = BASE_DIR / "static"
templates.env.globals["static_v"] = max(
    int(p.stat().st_mtime) for p in _static_dir.rglob("*") if p.is_file()
)


@app.get("/")
def root():
    return RedirectResponse("/admin/survey")


@app.get("/admin")
def admin_root():
    return RedirectResponse("/admin/survey")


@app.get("/admin/survey")
def survey_page(request: Request):
    # 매 요청마다 다시 읽는다 — csv_input에 파일을 넣고 새로고침하면 바로 반영
    return templates.TemplateResponse(
        request, "survey.html", {"nav": "survey", "report": build_report()}
    )


@app.get("/healthz")
def healthz():
    """서버 생존 확인용. 운영 스크립트가 호출한다."""
    return {"status": "ok"}
