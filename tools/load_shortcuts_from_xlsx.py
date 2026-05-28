import json
import re
from pathlib import Path

import openpyxl


SOURCE_XLSX = Path(r"C:\Users\kimso\Downloads\excel_shortcuts_500_dedup.xlsx")
TARGET_HTML = Path(r"C:\Users\kimso\Documents\Codex\2026-05-28\1-5-name-type-keywords-formula\index.html")

INTENT_MAP = {
    "저장": ["저장하기", "파일 저장", "작업 저장"],
    "열기": ["열어보기", "파일 열기", "창 열기"],
    "새": ["새로 만들기", "새 항목"],
    "인쇄": ["프린트", "출력", "인쇄 설정"],
    "찾기": ["검색", "찾아보기", "어디 있는지 찾기"],
    "바꾸기": ["치환", "찾아서 바꾸기", "일괄 변경"],
    "이동": ["이동하기", "바로 가기"],
    "선택": ["고르기", "범위 선택", "셀 선택"],
    "복사": ["복사하기", "복제"],
    "붙여넣기": ["붙이기", "값 붙여넣기", "서식 붙여넣기"],
    "삭제": ["지우기", "제거"],
    "숨기기": ["숨김", "표시 안 함"],
    "표시": ["보이기", "화면에 보이게"],
    "필터": ["걸러보기", "필터 메뉴", "자동 필터"],
    "정렬": ["순서 바꾸기", "오름차순", "내림차순"],
    "그룹": ["묶기", "윤곽"],
    "피벗": ["피벗테이블", "요약표"],
    "차트": ["그래프", "시각화"],
    "서식": ["모양 바꾸기", "형식 변경"],
    "글꼴": ["폰트", "글자 모양"],
    "색": ["색상", "컬러"],
    "테두리": ["선 넣기", "경계선"],
    "수식": ["계산식", "공식"],
    "계산": ["다시 계산", "재계산"],
    "이름": ["범위 이름", "이름 정의"],
    "메모": ["노트", "댓글"],
    "보호": ["잠금", "수정 방지"],
    "확대": ["줌", "크게 보기"],
    "축소": ["작게 보기", "줌아웃"],
    "창": ["창 관리", "화면 전환"],
    "시트": ["워크시트", "시트 탭"],
    "행": ["가로줄"],
    "열": ["세로줄"],
    "병합": ["셀 합치기", "합치기"],
    "줄 바꿈": ["셀 안 줄바꿈", "자동 줄바꿈"],
    "유효성": ["드롭다운", "입력 제한"],
    "중복": ["중복 제거", "겹친 값"],
    "텍스트": ["문자", "글자"],
    "도형": ["개체", "그림 개체"],
    "그림": ["이미지", "사진"],
    "매크로": ["자동화", "VBA"],
    "도움말": ["도움", "헬프"],
}


def split_keywords(value):
    if value is None:
        return []
    return [item.strip() for item in re.split(r"[,，]", str(value)) if item and item.strip()]


def dedupe_append(items, value):
    if value and value not in items:
        items.append(value)


def enrich_keywords(category, shortcut, feature, base_keywords, kind):
    keywords = []

    for value in split_keywords(base_keywords):
        dedupe_append(keywords, value)

    for value in [category, feature, kind, shortcut, shortcut.replace(" ", "")]:
        dedupe_append(keywords, str(value).strip())

    base_parts = split_keywords(base_keywords)
    for needle, extras in INTENT_MAP.items():
        if needle in feature or needle in category or any(needle in part for part in base_parts):
            for extra in extras:
                dedupe_append(keywords, extra)

    clean_feature = feature.replace("/", " ").replace("  ", " ").strip()
    dedupe_append(keywords, f"{clean_feature} 단축키")
    dedupe_append(keywords, f"{clean_feature} 하는 법")
    if "Alt +" in shortcut:
        dedupe_append(keywords, f"리본 메뉴로 {clean_feature}")

    return ", ".join(keywords)


def make_description(category, shortcut, feature, keywords, caution):
    desc = f"{category} 영역에서 '{feature}' 기능을 빠르게 실행하는 Excel 단축키입니다."
    desc += f" '{keywords}'처럼 떠오르는 말로 검색해도 찾을 수 있게 키워드를 넓혀 두었습니다."
    caution_text = str(caution or "")
    if "Alt 리본" in caution_text or shortcut.startswith("Alt +"):
        desc += " Alt 리본 접근키는 Windows용 Excel 기준이라 버전, 언어 UI, 리본 사용자 지정에 따라 달라질 수 있습니다."
    elif caution_text:
        desc += " Windows용 Excel 기준이며 일부 환경에서는 다르게 동작할 수 있습니다."
    return desc


def main():
    workbook = openpyxl.load_workbook(SOURCE_XLSX, read_only=True, data_only=True)
    sheet = workbook.active
    rows = list(sheet.iter_rows(values_only=True))[1:]
    shortcut_rows = []

    for row in rows:
        _, category, shortcut, feature, base_keywords, kind, caution, _ = row[:8]
        if not shortcut and str(feature or "").strip() == "수식 입력 시작":
            shortcut = "="

        if not shortcut or not feature:
            continue

        category = str(category or "").strip()
        shortcut = str(shortcut).strip()
        feature = str(feature).strip()
        kind = str(kind or "").strip()
        keywords = enrich_keywords(category, shortcut, feature, base_keywords or "", kind)
        desc = make_description(category, shortcut, feature, keywords, caution)
        shortcut_rows.append([category, shortcut, feature, keywords, desc])

    html = TARGET_HTML.read_text(encoding="utf-8")
    block = "const SHORTCUT_ROWS = " + json.dumps(shortcut_rows, ensure_ascii=False, indent=6) + ";"
    html = re.sub(r"const SHORTCUT_ROWS = \[[\s\S]*?\];", lambda _: block, html, count=1)
    TARGET_HTML.write_text(html, encoding="utf-8")

    print(json.dumps({
        "rows": len(shortcut_rows),
        "first": shortcut_rows[0],
        "last": shortcut_rows[-1],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
