import json
import re
from pathlib import Path


TARGET_HTML = Path(r"C:\Users\kimso\Documents\Codex\2026-05-28\1-5-name-type-keywords-formula\index.html")

FUNCTION_ROWS = [
    ["기본 계산", "SUM", "합계 계산", "합계, 더하기"],
    ["기본 계산", "AVERAGE", "평균 계산", "평균"],
    ["기본 계산", "COUNT", "숫자가 있는 셀 개수 계산", "숫자 개수"],
    ["기본 계산", "COUNTA", "비어 있지 않은 셀 개수 계산", "개수, 빈칸 제외"],
    ["기본 계산", "COUNTBLANK", "빈 셀 개수 계산", "빈칸 개수"],
    ["기본 계산", "MAX", "최댓값 반환", "최대값"],
    ["기본 계산", "MIN", "최솟값 반환", "최소값"],
    ["기본 계산", "MEDIAN", "중앙값 반환", "중앙값"],
    ["기본 계산", "ROUND", "지정 자릿수로 반올림", "반올림"],
    ["기본 계산", "ROUNDUP", "올림", "올림"],
    ["기본 계산", "ROUNDDOWN", "내림", "내림"],
    ["기본 계산", "INT", "정수로 내림", "정수"],
    ["기본 계산", "TRUNC", "소수점 이하 버림", "버림"],
    ["기본 계산", "MOD", "나머지 반환", "나머지"],
    ["기본 계산", "ABS", "절댓값 반환", "절대값"],
    ["조건 계산", "SUMIF", "조건에 맞는 값 합계", "조건 합계"],
    ["조건 계산", "SUMIFS", "여러 조건에 맞는 값 합계", "다중 조건 합계"],
    ["조건 계산", "COUNTIF", "조건에 맞는 셀 개수", "조건 개수"],
    ["조건 계산", "COUNTIFS", "여러 조건에 맞는 셀 개수", "다중 조건 개수"],
    ["조건 계산", "AVERAGEIF", "조건에 맞는 값 평균", "조건 평균"],
    ["조건 계산", "AVERAGEIFS", "여러 조건에 맞는 값 평균", "다중 조건 평균"],
    ["조건/논리", "IF", "조건에 따라 다른 값 반환", "조건문"],
    ["조건/논리", "IFS", "여러 조건을 순서대로 검사", "여러 조건"],
    ["조건/논리", "AND", "모든 조건이 TRUE인지 확인", "그리고"],
    ["조건/논리", "OR", "하나라도 TRUE인지 확인", "또는"],
    ["조건/논리", "NOT", "논리값 반전", "부정"],
    ["조건/논리", "IFERROR", "오류일 때 대체값 반환", "오류 처리"],
    ["조건/논리", "IFNA", "#N/A 오류일 때 대체값 반환", "NA 오류"],
    ["조건/논리", "SWITCH", "값에 따라 결과 선택", "조건 선택"],
    ["조건/논리", "CHOOSE", "순번에 따라 값 선택", "선택"],
    ["찾기/참조", "XLOOKUP", "범위에서 값을 찾아 대응 값 반환", "조회, 찾기"],
    ["찾기/참조", "VLOOKUP", "첫 열에서 값을 찾아 같은 행의 값 반환", "세로 찾기"],
    ["찾기/참조", "HLOOKUP", "첫 행에서 값을 찾아 같은 열의 값 반환", "가로 찾기"],
    ["찾기/참조", "INDEX", "지정 위치의 값 반환", "위치 값"],
    ["찾기/참조", "MATCH", "값의 상대 위치 반환", "위치 찾기"],
    ["찾기/참조", "XMATCH", "값의 상대 위치 반환, MATCH 개선형", "위치 찾기"],
    ["찾기/참조", "OFFSET", "기준 셀에서 떨어진 범위 반환", "범위 이동"],
    ["찾기/참조", "INDIRECT", "텍스트 참조를 실제 참조로 변환", "동적 참조"],
    ["찾기/참조", "ROW", "행 번호 반환", "행 번호"],
    ["찾기/참조", "COLUMN", "열 번호 반환", "열 번호"],
    ["찾기/참조", "ROWS", "범위의 행 개수 반환", "행 개수"],
    ["찾기/참조", "COLUMNS", "범위의 열 개수 반환", "열 개수"],
    ["찾기/참조", "ADDRESS", "행/열 번호로 셀 주소 생성", "셀 주소"],
    ["찾기/참조", "HYPERLINK", "하이퍼링크 생성", "링크"],
    ["텍스트", "LEFT", "왼쪽부터 문자 추출", "왼쪽 추출"],
    ["텍스트", "RIGHT", "오른쪽부터 문자 추출", "오른쪽 추출"],
    ["텍스트", "MID", "중간 문자 추출", "중간 추출"],
    ["텍스트", "LEN", "문자 수 계산", "글자 수"],
    ["텍스트", "FIND", "대소문자 구분하여 위치 찾기", "문자 위치"],
    ["텍스트", "SEARCH", "대소문자 구분 없이 위치 찾기", "문자 검색"],
    ["텍스트", "REPLACE", "위치 기준으로 문자 바꾸기", "문자 바꾸기"],
    ["텍스트", "SUBSTITUTE", "특정 텍스트를 다른 텍스트로 바꾸기", "텍스트 치환"],
    ["텍스트", "TEXT", "숫자/날짜를 지정 형식의 텍스트로 변환", "표시 형식"],
    ["텍스트", "VALUE", "텍스트 숫자를 숫자로 변환", "숫자 변환"],
    ["텍스트", "CONCAT", "텍스트 연결", "문자 합치기"],
    ["텍스트", "TEXTJOIN", "구분자를 넣어 텍스트 연결", "구분자 합치기"],
    ["텍스트", "TRIM", "불필요한 공백 제거", "공백 제거"],
    ["텍스트", "CLEAN", "인쇄할 수 없는 문자 제거", "문자 정리"],
    ["텍스트", "UPPER", "대문자로 변환", "대문자"],
    ["텍스트", "LOWER", "소문자로 변환", "소문자"],
    ["텍스트", "PROPER", "단어 첫 글자를 대문자로 변환", "첫 글자 대문자"],
    ["텍스트", "EXACT", "두 텍스트가 정확히 같은지 비교", "텍스트 비교"],
    ["날짜/시간", "TODAY", "오늘 날짜 반환", "오늘"],
    ["날짜/시간", "NOW", "현재 날짜와 시간 반환", "현재 시간"],
    ["날짜/시간", "DATE", "연/월/일로 날짜 생성", "날짜 만들기"],
    ["날짜/시간", "YEAR", "날짜에서 연도 추출", "연도"],
    ["날짜/시간", "MONTH", "날짜에서 월 추출", "월"],
    ["날짜/시간", "DAY", "날짜에서 일 추출", "일"],
    ["날짜/시간", "HOUR", "시간에서 시 추출", "시"],
    ["날짜/시간", "MINUTE", "시간에서 분 추출", "분"],
    ["날짜/시간", "SECOND", "시간에서 초 추출", "초"],
    ["날짜/시간", "DATEDIF", "두 날짜 사이의 기간 계산", "날짜 차이"],
    ["날짜/시간", "EDATE", "지정 개월 전/후 날짜 반환", "몇개월 후"],
    ["날짜/시간", "EOMONTH", "월말 날짜 반환", "말일"],
    ["날짜/시간", "WEEKDAY", "요일 번호 반환", "요일"],
    ["날짜/시간", "WEEKNUM", "연중 주차 반환", "주차"],
    ["날짜/시간", "WORKDAY", "근무일 기준 날짜 계산", "영업일"],
    ["날짜/시간", "NETWORKDAYS", "두 날짜 사이 근무일 수 계산", "근무일 수"],
    ["동적 배열", "FILTER", "조건에 맞는 데이터만 필터링", "필터, 조건 추출"],
    ["동적 배열", "SORT", "범위 또는 배열 정렬", "정렬"],
    ["동적 배열", "SORTBY", "다른 기준으로 배열 정렬", "기준 정렬"],
    ["동적 배열", "UNIQUE", "고유값 추출", "중복 제거"],
    ["동적 배열", "SEQUENCE", "연속 숫자 배열 생성", "순번 생성"],
    ["동적 배열", "RANDARRAY", "난수 배열 생성", "랜덤 배열"],
    ["동적 배열", "TRANSPOSE", "행과 열 전환", "행열 바꿈"],
    ["동적 배열", "TAKE", "배열의 앞/뒤 일부 반환", "일부 추출"],
    ["동적 배열", "DROP", "배열의 앞/뒤 일부 제외", "일부 제외"],
    ["동적 배열", "CHOOSECOLS", "배열에서 특정 열 선택", "열 선택"],
    ["동적 배열", "CHOOSEROWS", "배열에서 특정 행 선택", "행 선택"],
    ["동적 배열", "VSTACK", "배열을 세로로 결합", "세로 결합"],
    ["동적 배열", "HSTACK", "배열을 가로로 결합", "가로 결합"],
    ["데이터 정리", "ISBLANK", "빈 셀인지 확인", "빈칸 확인"],
    ["데이터 정리", "ISNUMBER", "숫자인지 확인", "숫자 확인"],
    ["데이터 정리", "ISTEXT", "텍스트인지 확인", "텍스트 확인"],
    ["데이터 정리", "ISERROR", "오류인지 확인", "오류 확인"],
    ["데이터 정리", "ISNA", "#N/A 오류인지 확인", "NA 확인"],
    ["통계/분석", "RANK.EQ", "순위 계산", "순위"],
    ["통계/분석", "LARGE", "n번째 큰 값 반환", "큰 값"],
    ["통계/분석", "SMALL", "n번째 작은 값 반환", "작은 값"],
    ["고급 수식", "LET", "수식 안에서 이름을 지정해 재사용", "변수, 수식 정리"],
]

FORMULAS = {
    "SUM": "=SUM(number1, [number2], ...)",
    "AVERAGE": "=AVERAGE(number1, [number2], ...)",
    "COUNT": "=COUNT(value1, [value2], ...)",
    "COUNTA": "=COUNTA(value1, [value2], ...)",
    "COUNTBLANK": "=COUNTBLANK(range)",
    "MAX": "=MAX(number1, [number2], ...)",
    "MIN": "=MIN(number1, [number2], ...)",
    "MEDIAN": "=MEDIAN(number1, [number2], ...)",
    "ROUND": "=ROUND(number, num_digits)",
    "ROUNDUP": "=ROUNDUP(number, num_digits)",
    "ROUNDDOWN": "=ROUNDDOWN(number, num_digits)",
    "INT": "=INT(number)",
    "TRUNC": "=TRUNC(number, [num_digits])",
    "MOD": "=MOD(number, divisor)",
    "ABS": "=ABS(number)",
    "SUMIF": "=SUMIF(range, criteria, [sum_range])",
    "SUMIFS": "=SUMIFS(sum_range, criteria_range1, criteria1, ...)",
    "COUNTIF": "=COUNTIF(range, criteria)",
    "COUNTIFS": "=COUNTIFS(criteria_range1, criteria1, ...)",
    "AVERAGEIF": "=AVERAGEIF(range, criteria, [average_range])",
    "AVERAGEIFS": "=AVERAGEIFS(average_range, criteria_range1, criteria1, ...)",
    "IF": "=IF(logical_test, value_if_true, value_if_false)",
    "IFS": "=IFS(logical_test1, value_if_true1, ...)",
    "AND": "=AND(logical1, [logical2], ...)",
    "OR": "=OR(logical1, [logical2], ...)",
    "NOT": "=NOT(logical)",
    "IFERROR": "=IFERROR(value, value_if_error)",
    "IFNA": "=IFNA(value, value_if_na)",
    "SWITCH": "=SWITCH(expression, value1, result1, ..., [default])",
    "CHOOSE": "=CHOOSE(index_num, value1, [value2], ...)",
    "XLOOKUP": "=XLOOKUP(lookup_value, lookup_array, return_array, [if_not_found])",
    "VLOOKUP": "=VLOOKUP(lookup_value, table_array, col_index_num, [range_lookup])",
    "HLOOKUP": "=HLOOKUP(lookup_value, table_array, row_index_num, [range_lookup])",
    "INDEX": "=INDEX(array, row_num, [column_num])",
    "MATCH": "=MATCH(lookup_value, lookup_array, [match_type])",
    "XMATCH": "=XMATCH(lookup_value, lookup_array, [match_mode], [search_mode])",
    "OFFSET": "=OFFSET(reference, rows, cols, [height], [width])",
    "INDIRECT": "=INDIRECT(ref_text, [a1])",
    "ROW": "=ROW([reference])",
    "COLUMN": "=COLUMN([reference])",
    "ROWS": "=ROWS(array)",
    "COLUMNS": "=COLUMNS(array)",
    "ADDRESS": "=ADDRESS(row_num, column_num, [abs_num], [a1], [sheet_text])",
    "HYPERLINK": "=HYPERLINK(link_location, [friendly_name])",
    "LEFT": "=LEFT(text, [num_chars])",
    "RIGHT": "=RIGHT(text, [num_chars])",
    "MID": "=MID(text, start_num, num_chars)",
    "LEN": "=LEN(text)",
    "FIND": "=FIND(find_text, within_text, [start_num])",
    "SEARCH": "=SEARCH(find_text, within_text, [start_num])",
    "REPLACE": "=REPLACE(old_text, start_num, num_chars, new_text)",
    "SUBSTITUTE": "=SUBSTITUTE(text, old_text, new_text, [instance_num])",
    "TEXT": "=TEXT(value, format_text)",
    "VALUE": "=VALUE(text)",
    "CONCAT": "=CONCAT(text1, [text2], ...)",
    "TEXTJOIN": "=TEXTJOIN(delimiter, ignore_empty, text1, ...)",
    "TRIM": "=TRIM(text)",
    "CLEAN": "=CLEAN(text)",
    "UPPER": "=UPPER(text)",
    "LOWER": "=LOWER(text)",
    "PROPER": "=PROPER(text)",
    "EXACT": "=EXACT(text1, text2)",
    "TODAY": "=TODAY()",
    "NOW": "=NOW()",
    "DATE": "=DATE(year, month, day)",
    "YEAR": "=YEAR(serial_number)",
    "MONTH": "=MONTH(serial_number)",
    "DAY": "=DAY(serial_number)",
    "HOUR": "=HOUR(serial_number)",
    "MINUTE": "=MINUTE(serial_number)",
    "SECOND": "=SECOND(serial_number)",
    "DATEDIF": "=DATEDIF(start_date, end_date, unit)",
    "EDATE": "=EDATE(start_date, months)",
    "EOMONTH": "=EOMONTH(start_date, months)",
    "WEEKDAY": "=WEEKDAY(serial_number, [return_type])",
    "WEEKNUM": "=WEEKNUM(serial_number, [return_type])",
    "WORKDAY": "=WORKDAY(start_date, days, [holidays])",
    "NETWORKDAYS": "=NETWORKDAYS(start_date, end_date, [holidays])",
    "FILTER": "=FILTER(array, include, [if_empty])",
    "SORT": "=SORT(array, [sort_index], [sort_order], [by_col])",
    "SORTBY": "=SORTBY(array, by_array1, [sort_order1], ...)",
    "UNIQUE": "=UNIQUE(array, [by_col], [exactly_once])",
    "SEQUENCE": "=SEQUENCE(rows, [columns], [start], [step])",
    "RANDARRAY": "=RANDARRAY([rows], [columns], [min], [max], [whole_number])",
    "TRANSPOSE": "=TRANSPOSE(array)",
    "TAKE": "=TAKE(array, rows, [columns])",
    "DROP": "=DROP(array, rows, [columns])",
    "CHOOSECOLS": "=CHOOSECOLS(array, col_num1, [col_num2], ...)",
    "CHOOSEROWS": "=CHOOSEROWS(array, row_num1, [row_num2], ...)",
    "VSTACK": "=VSTACK(array1, [array2], ...)",
    "HSTACK": "=HSTACK(array1, [array2], ...)",
    "ISBLANK": "=ISBLANK(value)",
    "ISNUMBER": "=ISNUMBER(value)",
    "ISTEXT": "=ISTEXT(value)",
    "ISERROR": "=ISERROR(value)",
    "ISNA": "=ISNA(value)",
    "RANK.EQ": "=RANK.EQ(number, ref, [order])",
    "LARGE": "=LARGE(array, k)",
    "SMALL": "=SMALL(array, k)",
    "LET": "=LET(name1, value1, calculation)",
}

INTENT_MAP = {
    "합계": ["더하기", "총합", "전체 더하기"],
    "평균": ["평균값", "보통값"],
    "개수": ["몇 개", "셀 세기", "카운트"],
    "빈": ["빈칸", "비어있는 셀"],
    "조건": ["~이면", "조건부", "맞는 것만"],
    "오류": ["에러", "오류 숨기기", "대체값"],
    "찾": ["조회", "검색", "값 가져오기"],
    "위치": ["몇 번째", "좌표", "자리"],
    "문자": ["텍스트", "글자"],
    "공백": ["띄어쓰기", "빈칸 정리"],
    "날짜": ["일자", "기간"],
    "시간": ["시각", "현재 시간"],
    "정렬": ["순서 바꾸기", "오름차순", "내림차순"],
    "중복": ["고유값", "유일한 값"],
    "행": ["가로줄", "row"],
    "열": ["세로줄", "column"],
    "숫자": ["number", "수치"],
    "순위": ["랭킹", "등수"],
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
        if needle in feature or needle in base or needle in category:
            for extra in extras:
                add_unique(keywords, extra)
    return keywords


def make_keys(name):
    return [char for char in name if char.isalnum()]


def main():
    items = []
    for category, name, feature, base_keywords in FUNCTION_ROWS:
        keywords = make_keywords(category, name, feature, base_keywords)
        items.append({
            "name": name,
            "type": "함수",
            "keywords": keywords,
            "formula": FORMULAS.get(name, f"={name}(...)"),
            "desc": f"{category} 영역의 '{feature}' 함수입니다. 초보자는 '{', '.join(keywords[:6])}' 같은 말로 검색해서 찾을 수 있습니다.",
            "keys": make_keys(name),
        })

    html = TARGET_HTML.read_text(encoding="utf-8")
    block = "const FUNCTION_ITEMS = " + json.dumps(items, ensure_ascii=False, indent=6) + ";"
    html = re.sub(r"const FUNCTION_ITEMS = \[[\s\S]*?\];", lambda _: block, html, count=1)
    TARGET_HTML.write_text(html, encoding="utf-8")
    print(json.dumps({"rows": len(items), "first": items[0], "last": items[-1]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
