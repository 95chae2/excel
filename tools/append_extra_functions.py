import json
import re
from pathlib import Path


TARGET_HTML = Path(r"C:\Users\kimso\Documents\Codex\2026-05-28\1-5-name-type-keywords-formula\index.html")

ROWS = [
    ["집계/피벗", "GROUPBY", "수식으로 피벗처럼 그룹별 집계", "그룹별 집계, 피벗 요약, 그룹 합계"],
    ["집계/피벗", "PIVOTBY", "수식으로 행/열 기준 피벗 요약", "피벗 요약, 행 열 집계, 교차표"],
    ["집계/피벗", "PERCENTOF", "GROUPBY, PIVOTBY와 함께 비중 계산", "비중 계산, 퍼센트 구성비, 점유율"],
    ["데이터베이스", "DGET", "조건에 맞는 단일 레코드 추출", "DB 단일 값, 조건 조회"],
    ["데이터베이스", "DCOUNTA", "데이터베이스에서 비어 있지 않은 값 개수 계산", "DB 개수, 빈칸 제외"],
    ["기본 계산", "PRODUCT", "곱셈 집계", "곱하기, 누적 곱"],
    ["조건 계산", "SUMPRODUCT", "조건부 합계, 가중평균, 배열 계산", "조건부 합계, 가중평균, 배열 계산"],
    ["기본 계산", "CEILING.MATH", "특정 단위로 올림", "단위 올림, 배수 올림"],
    ["기본 계산", "FLOOR.MATH", "특정 단위로 내림", "단위 내림, 배수 내림"],
    ["기본 계산", "MROUND", "특정 배수로 반올림", "배수 반올림"],
    ["기본 계산", "RAND", "난수 생성", "랜덤, 무작위 숫자"],
    ["기본 계산", "RANDBETWEEN", "범위 내 랜덤 숫자 생성", "랜덤 범위, 무작위 정수"],
    ["집계/분석", "AGGREGATE", "오류나 숨김 행을 제외하고 집계", "오류 제외, 숨김 행 제외, 필터 집계"],
    ["집계/분석", "SUBTOTAL", "필터된 데이터 집계", "필터 합계, 부분합"],
    ["공학 함수", "CONVERT", "숫자를 다른 단위로 변환", "단위 변환, 공학 변환"],
    ["공학 함수", "DEC2HEX", "10진수를 16진수로 변환", "진수 변환, 16진수"],
    ["공학 함수", "HEX2DEC", "16진수를 10진수로 변환", "진수 변환, 10진수"],
    ["복소수 함수", "IMABS", "복소수의 절댓값 반환", "복소수 절대값"],
    ["복소수 함수", "IMREAL", "복소수의 실수부 반환", "복소수 실수부"],
    ["복소수 함수", "IMAGINARY", "복소수의 허수부 반환", "복소수 허수부"],
    ["삼각함수", "SIN", "각도의 사인값 계산", "사인, 삼각함수"],
    ["삼각함수", "COS", "각도의 코사인값 계산", "코사인, 삼각함수"],
    ["삼각함수", "TAN", "각도의 탄젠트값 계산", "탄젠트, 삼각함수"],
    ["삼각함수", "PI", "원주율 파이 값 반환", "파이, 원주율"],
    ["삼각함수", "RADIANS", "도를 라디안으로 변환", "라디안 변환"],
    ["확률/분포 함수", "NORM.DIST", "정규분포 확률값 계산", "정규분포, 확률분포"],
    ["확률/분포 함수", "T.DIST", "t분포 확률값 계산", "t분포, 통계 분포"],
    ["확률/분포 함수", "BINOM.DIST", "이항분포 확률값 계산", "이항분포, 성공 확률"],
    ["웹 함수", "WEBSERVICE", "웹 서비스에서 데이터 가져오기", "웹 데이터, API 호출"],
    ["웹 함수", "FILTERXML", "XML 텍스트에서 원하는 값 추출", "XML 추출, 웹 데이터 정리"],
    ["큐브 함수", "CUBEVALUE", "큐브 데이터베이스에서 집계 값 반환", "큐브 값, OLAP 값"],
    ["큐브 함수", "CUBEMEMBER", "큐브에서 멤버 또는 튜플 반환", "큐브 멤버, OLAP 멤버"],
]

FORMULAS = {
    "GROUPBY": "=GROUPBY(row_fields, values, function, [field_headers], [total_depth], [sort_order], [filter_array])",
    "PIVOTBY": "=PIVOTBY(row_fields, col_fields, values, function, [field_headers], [row_total_depth], [row_sort_order], [col_total_depth], [col_sort_order], [filter_array])",
    "PERCENTOF": "=PERCENTOF(data_subset, data_all)",
    "DGET": "=DGET(database, field, criteria)",
    "DCOUNTA": "=DCOUNTA(database, field, criteria)",
    "PRODUCT": "=PRODUCT(number1, [number2], ...)",
    "SUMPRODUCT": "=SUMPRODUCT(array1, [array2], ...)",
    "CEILING.MATH": "=CEILING.MATH(number, [significance], [mode])",
    "FLOOR.MATH": "=FLOOR.MATH(number, [significance], [mode])",
    "MROUND": "=MROUND(number, multiple)",
    "RAND": "=RAND()",
    "RANDBETWEEN": "=RANDBETWEEN(bottom, top)",
    "AGGREGATE": "=AGGREGATE(function_num, options, ref1, [ref2], ...)",
    "SUBTOTAL": "=SUBTOTAL(function_num, ref1, [ref2], ...)",
    "CONVERT": "=CONVERT(number, from_unit, to_unit)",
    "DEC2HEX": "=DEC2HEX(number, [places])",
    "HEX2DEC": "=HEX2DEC(number)",
    "IMABS": "=IMABS(inumber)",
    "IMREAL": "=IMREAL(inumber)",
    "IMAGINARY": "=IMAGINARY(inumber)",
    "SIN": "=SIN(number)",
    "COS": "=COS(number)",
    "TAN": "=TAN(number)",
    "PI": "=PI()",
    "RADIANS": "=RADIANS(angle)",
    "NORM.DIST": "=NORM.DIST(x, mean, standard_dev, cumulative)",
    "T.DIST": "=T.DIST(x, deg_freedom, cumulative)",
    "BINOM.DIST": "=BINOM.DIST(number_s, trials, probability_s, cumulative)",
    "WEBSERVICE": "=WEBSERVICE(url)",
    "FILTERXML": "=FILTERXML(xml, xpath)",
    "CUBEVALUE": "=CUBEVALUE(connection, [member_expression1], ...)",
    "CUBEMEMBER": "=CUBEMEMBER(connection, member_expression, [caption])",
}

INTENT_MAP = {
    "집계": ["요약", "합계", "그룹 요약"],
    "피벗": ["피벗테이블", "교차표"],
    "비중": ["퍼센트", "구성비", "점유율"],
    "조건": ["기준에 맞는", "조건부"],
    "랜덤": ["무작위", "난수"],
    "오류": ["에러", "오류 무시"],
    "필터": ["보이는 행", "필터 결과"],
    "단위": ["변환", "공학"],
    "복소수": ["허수", "실수부"],
    "분포": ["확률", "통계"],
    "웹": ["인터넷", "API", "XML"],
    "큐브": ["OLAP", "데이터 모델"],
}


def split_keywords(value):
    return [item.strip() for item in re.split(r"[,，]", value) if item and item.strip()]


def add_unique(items, value):
    if value and value not in items:
        items.append(value)


def make_keywords(category, name, feature, base):
    keywords = []
    for value in split_keywords(base):
        add_unique(keywords, value)
    for value in [category, feature, name, f"{name} 함수", f"{feature} 함수", f"{feature} 하는 법"]:
        add_unique(keywords, value)
    for needle, extras in INTENT_MAP.items():
        if needle in category or needle in feature or needle in base:
            for extra in extras:
                add_unique(keywords, extra)
    return keywords


def make_keys(name):
    return [char for char in name if char.isalnum()]


def make_item(category, name, feature, base_keywords):
    keywords = make_keywords(category, name, feature, base_keywords)
    return {
        "name": name,
        "type": "함수",
        "keywords": keywords,
        "formula": FORMULAS.get(name, f"={name}(...)"),
        "desc": f"{category} 영역의 '{feature}' 함수입니다. 초보자는 '{', '.join(keywords[:6])}' 같은 말로 검색해서 찾을 수 있습니다.",
        "keys": make_keys(name),
    }


def main():
    html = TARGET_HTML.read_text(encoding="utf-8")
    match = re.search(r"const FUNCTION_ITEMS = (\[[\s\S]*?\]);", html)
    if not match:
        raise RuntimeError("FUNCTION_ITEMS block not found")

    existing = json.loads(match.group(1))
    seen = {item["name"] for item in existing}
    appended = []
    for row in ROWS:
        if row[1] in seen:
            continue
        appended.append(make_item(*row))
        seen.add(row[1])

    combined = existing + appended
    block = "const FUNCTION_ITEMS = " + json.dumps(combined, ensure_ascii=False, indent=6) + ";"
    html = re.sub(r"const FUNCTION_ITEMS = \[[\s\S]*?\];", lambda _: block, html, count=1)
    TARGET_HTML.write_text(html, encoding="utf-8")

    print(json.dumps({
        "existing": len(existing),
        "added": len(appended),
        "total": len(combined),
        "first_added": appended[0]["name"] if appended else None,
        "last_added": appended[-1]["name"] if appended else None,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
