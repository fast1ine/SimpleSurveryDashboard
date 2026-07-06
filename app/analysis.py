"""csv_input 폴더의 설문 CSV를 Pandas로 집계한다.

파이썬 학습자료 14·15(Pandas)의 핵심 기법을 그대로 사용한다:
- read_csv 로 CSV → DataFrame  (학습자료 14-3f, 15-1d)
- pd.concat 으로 객체 결합     (학습자료 15-1a)
- Series.value_counts / nunique 로 빈도 집계 (Series 활용, 학습자료 14-3d)
"""
from pathlib import Path

import pandas as pd

CSV_DIR = Path(__file__).resolve().parent.parent / "csv_input"

# 설문 문항 컬럼 — 이 컬럼별로 인기 순위를 만든다
QUESTION_COLUMNS = ["선호 남자 배우", "선호 여자 배우", "선호 캐릭터"]


def load_frames() -> tuple[pd.DataFrame, list[dict]]:
    """csv_input/*.csv 를 모두 읽어 하나의 DataFrame으로 결합한다.

    파일별 행 수 목록도 함께 반환해 페이지에 '읽은 파일' 현황을 보여준다.
    """
    frames = []
    files = []
    for path in sorted(CSV_DIR.glob("*.csv")):
        # utf-8-sig: 엑셀이 붙이는 BOM을 제거하고 읽는다
        df = pd.read_csv(path, encoding="utf-8-sig")
        frames.append(df)
        files.append({"name": path.name, "rows": len(df)})
    if not frames:
        return pd.DataFrame(), files
    merged = pd.concat(frames, ignore_index=True)
    return merged, files


def _ranking(series: pd.Series, top: int = 8) -> list[dict]:
    """Series → value_counts 상위 top개를 [{label, count}] 로 변환."""
    counts = series.dropna().value_counts().head(top)
    return [{"label": str(label), "count": int(count)} for label, count in counts.items()]


def build_report() -> dict:
    """페이지 렌더링에 필요한 모든 집계를 한 번에 만든다."""
    df, files = load_frames()
    if df.empty:
        return {"empty": True, "files": files}

    school = df["학교"]
    rankings = [
        {"title": f"{col} 인기 순위", "rows": _ranking(df[col])}
        for col in QUESTION_COLUMNS
        if col in df.columns
    ]
    top_actor = df[QUESTION_COLUMNS[0]].value_counts()
    top_char = df["선호 캐릭터"].value_counts()

    return {
        "empty": False,
        "files": files,
        "total": len(df),                     # 총 응답 수
        "school_count": int(school.nunique()),  # 참여 학교 수
        "top_actor": str(top_actor.index[0]),   # 최다 득표 남자 배우
        "top_char": str(top_char.index[0]),     # 최다 득표 캐릭터
        "school_rows": _ranking(school, top=10),
        "rankings": rankings,
    }
