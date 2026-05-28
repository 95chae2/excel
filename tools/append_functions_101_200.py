import json
import re
from pathlib import Path


TARGET_HTML = Path(r"C:\Users\kimso\Documents\Codex\2026-05-28\1-5-name-type-keywords-formula\index.html")

ROWS = [
    ["고급 수식", "LAMBDA", "사용자 정의 함수처럼 수식 만들기", "사용자 함수, 고급 수식"],
    ["고급 수식", "MAP", "배열의 각 값에 LAMBDA 적용", "반복 계산"],
    ["고급 수식", "REDUCE", "배열을 누적 계산해 하나의 결과 반환", "누적 계산"],
    ["고급 수식", "SCAN", "배열의 누적 계산 과정을 배열로 반환", "누적 배열"],
    ["고급 수식", "MAKEARRAY", "행/열 크기에 맞춰 배열 생성", "배열 만들기"],
    ["고급 수식", "BYROW", "각 행마다 LAMBDA 계산 적용", "행별 계산"],
    ["고급 수식", "BYCOL", "각 열마다 LAMBDA 계산 적용", "열별 계산"],
    ["고급 수식", "ISOMITTED", "LAMBDA 인수가 생략됐는지 확인", "생략 인수"],
    ["동적 배열", "WRAPROWS", "데이터를 지정 개수마다 행으로 감싸기", "행 변환"],
    ["동적 배열", "WRAPCOLS", "데이터를 지정 개수마다 열로 감싸기", "열 변환"],
    ["동적 배열", "TOROW", "배열을 한 행으로 변환", "한 줄 변환"],
    ["동적 배열", "TOCOL", "배열을 한 열로 변환", "한 열 변환"],
    ["동적 배열", "EXPAND", "배열을 지정 크기로 확장", "배열 확장"],
    ["동적 배열", "TEXTSPLIT", "텍스트를 구분자로 나누기", "텍스트 분리"],
    ["동적 배열", "TEXTBEFORE", "특정 구분자 앞 텍스트 추출", "앞부분 추출"],
    ["동적 배열", "TEXTAFTER", "특정 구분자 뒤 텍스트 추출", "뒷부분 추출"],
    ["찾기/참조", "LOOKUP", "한 행/열 또는 배열에서 값 찾기", "조회"],
    ["찾기/참조", "FORMULATEXT", "셀에 입력된 수식을 텍스트로 반환", "수식 텍스트"],
    ["찾기/참조", "GETPIVOTDATA", "피벗 테이블에서 데이터 추출", "피벗 값"],
    ["찾기/참조", "AREAS", "참조 영역 개수 반환", "참조 영역"],
    ["찾기/참조", "DROP", "배열에서 앞/뒤 행 또는 열 제외", "배열 제외"],
    ["찾기/참조", "TAKE", "배열에서 앞/뒤 행 또는 열 추출", "배열 추출"],
    ["찾기/참조", "CHOOSECOLS", "배열에서 특정 열만 선택", "열 추출"],
    ["찾기/참조", "CHOOSEROWS", "배열에서 특정 행만 선택", "행 추출"],
    ["찾기/참조", "VSTACK", "배열을 세로로 결합", "세로 합치기"],
    ["찾기/참조", "HSTACK", "배열을 가로로 결합", "가로 합치기"],
    ["텍스트", "REPT", "텍스트를 지정 횟수만큼 반복", "반복 문자"],
    ["텍스트", "CHAR", "코드 번호에 해당하는 문자 반환", "문자 코드"],
    ["텍스트", "CODE", "문자의 코드 번호 반환", "문자 번호"],
    ["텍스트", "UNICHAR", "유니코드 번호에 해당하는 문자 반환", "유니코드 문자"],
    ["텍스트", "UNICODE", "문자의 유니코드 번호 반환", "유니코드 번호"],
    ["텍스트", "NUMBERVALUE", "지역 설정과 무관하게 텍스트 숫자 변환", "숫자 변환"],
    ["텍스트", "DOLLAR", "숫자를 통화 형식 텍스트로 변환", "금액 텍스트"],
    ["텍스트", "FIXED", "숫자를 고정 소수점 텍스트로 변환", "소수점 텍스트"],
    ["텍스트", "ASC", "전각 문자를 반각 문자로 변환", "반각 변환"],
    ["텍스트", "JIS", "반각 문자를 전각 문자로 변환", "전각 변환"],
    ["텍스트", "BAHTTEXT", "숫자를 태국어 바트 텍스트로 변환", "바트 텍스트"],
    ["텍스트", "PHONETIC", "일본어 후리가나 추출", "일본어 발음"],
    ["날짜/시간", "TIME", "시/분/초로 시간 생성", "시간 만들기"],
    ["날짜/시간", "DATEVALUE", "텍스트 날짜를 날짜 값으로 변환", "날짜 변환"],
    ["날짜/시간", "TIMEVALUE", "텍스트 시간을 시간 값으로 변환", "시간 변환"],
    ["날짜/시간", "DAYS", "두 날짜 사이 일수 계산", "날짜 차이"],
    ["날짜/시간", "DAYS360", "1년 360일 기준으로 일수 계산", "360일 계산"],
    ["날짜/시간", "YEARFRAC", "두 날짜 사이 연 단위 비율 계산", "연차 계산"],
    ["날짜/시간", "ISOWEEKNUM", "ISO 기준 연중 주차 반환", "ISO 주차"],
    ["날짜/시간", "WORKDAY.INTL", "주말 설정을 반영해 근무일 계산", "근무일 계산"],
    ["날짜/시간", "NETWORKDAYS.INTL", "주말 설정을 반영해 근무일 수 계산", "영업일 수"],
    ["정보", "ISFORMULA", "셀에 수식이 있는지 확인", "수식 확인"],
    ["정보", "ISLOGICAL", "값이 TRUE/FALSE인지 확인", "논리값 확인"],
    ["정보", "ISREF", "값이 참조인지 확인", "참조 확인"],
    ["정보", "ISNONTEXT", "텍스트가 아닌 값인지 확인", "비텍스트"],
    ["정보", "TYPE", "값의 데이터 유형 번호 반환", "데이터 유형"],
    ["정보", "N", "값을 숫자로 변환", "숫자화"],
    ["정보", "NA", "#N/A 오류 반환", "NA 오류 만들기"],
    ["정보", "ERROR.TYPE", "오류 유형 번호 반환", "오류 종류"],
    ["정보", "SHEET", "시트 번호 반환", "시트 번호"],
    ["정보", "SHEETS", "참조의 시트 수 반환", "시트 개수"],
    ["정보", "CELL", "셀의 서식, 위치, 내용 정보 반환", "셀 정보"],
    ["정보", "INFO", "현재 운영 환경 정보 반환", "환경 정보"],
    ["정보", "T", "값이 텍스트면 텍스트 반환", "텍스트 확인"],
    ["통계", "STDEV.S", "표본 표준편차 계산", "표준편차"],
    ["통계", "STDEV.P", "모집단 표준편차 계산", "모집단 표준편차"],
    ["통계", "VAR.S", "표본 분산 계산", "분산"],
    ["통계", "VAR.P", "모집단 분산 계산", "모집단 분산"],
    ["통계", "PERCENTILE.INC", "백분위수 계산, 양끝 포함", "백분위"],
    ["통계", "PERCENTILE.EXC", "백분위수 계산, 양끝 제외", "백분위 제외"],
    ["통계", "QUARTILE.INC", "사분위수 계산, 양끝 포함", "사분위"],
    ["통계", "QUARTILE.EXC", "사분위수 계산, 양끝 제외", "사분위 제외"],
    ["통계", "RANK.AVG", "동점 평균 순위 반환", "평균 순위"],
    ["통계", "PERCENTRANK.INC", "값의 백분율 순위 계산", "백분율 순위"],
    ["통계", "MODE.SNGL", "최빈값 하나 반환", "최빈값"],
    ["통계", "MODE.MULT", "여러 최빈값 반환", "복수 최빈값"],
    ["통계", "FREQUENCY", "구간별 빈도 계산", "빈도"],
    ["통계", "CORREL", "두 데이터 집합의 상관계수 계산", "상관관계"],
    ["통계", "COVARIANCE.P", "모집단 공분산 계산", "공분산"],
    ["통계", "FORECAST.LINEAR", "선형 추세로 미래 값 예측", "예측"],
    ["통계", "TREND", "선형 추세 값 반환", "추세"],
    ["통계", "GROWTH", "지수 성장 추세 값 반환", "성장 추세"],
    ["통계", "LINEST", "선형 회귀 통계값 반환", "회귀분석"],
    ["통계", "SLOPE", "회귀선의 기울기 반환", "기울기"],
    ["재무", "PMT", "대출 상환액 계산", "대출 상환"],
    ["재무", "FV", "미래 가치 계산", "미래가치"],
    ["재무", "PV", "현재 가치 계산", "현재가치"],
    ["재무", "NPV", "순현재가치 계산", "순현재가치"],
    ["재무", "IRR", "내부수익률 계산", "수익률"],
    ["재무", "RATE", "기간별 이자율 계산", "이자율"],
    ["재무", "NPER", "투자/대출 기간 계산", "기간 계산"],
    ["재무", "IPMT", "특정 기간 이자 지급액 계산", "이자 지급액"],
    ["재무", "PPMT", "특정 기간 원금 지급액 계산", "원금 지급액"],
    ["재무", "CUMIPMT", "누적 이자 계산", "누적 이자"],
    ["재무", "CUMPRINC", "누적 원금 계산", "누적 원금"],
    ["재무", "SLN", "정액법 감가상각 계산", "감가상각"],
    ["재무", "DB", "정률법 감가상각 계산", "정률 감가상각"],
    ["재무", "DDB", "이중체감법 감가상각 계산", "이중 감가상각"],
    ["재무", "XNPV", "날짜가 불규칙한 현금흐름의 순현재가치", "비정기 NPV"],
    ["재무", "XIRR", "날짜가 불규칙한 현금흐름의 내부수익률", "비정기 IRR"],
    ["데이터베이스", "DSUM", "조건에 맞는 데이터베이스 합계", "DB 합계"],
    ["데이터베이스", "DCOUNT", "조건에 맞는 숫자 개수 계산", "DB 개수"],
    ["데이터베이스", "DAVERAGE", "조건에 맞는 데이터베이스 평균", "DB 평균"],
    ["데이터베이스", "DMAX", "조건에 맞는 데이터베이스 최댓값", "DB 최대값"],
]

FORMULAS = {
    "LAMBDA": "=LAMBDA(parameter, calculation)",
    "MAP": "=MAP(array1, LAMBDA(value, calculation))",
    "REDUCE": "=REDUCE([initial_value], array, LAMBDA(accumulator, value, calculation))",
    "SCAN": "=SCAN([initial_value], array, LAMBDA(accumulator, value, calculation))",
    "MAKEARRAY": "=MAKEARRAY(rows, cols, LAMBDA(row, col, calculation))",
    "BYROW": "=BYROW(array, LAMBDA(row, calculation))",
    "BYCOL": "=BYCOL(array, LAMBDA(column, calculation))",
    "ISOMITTED": "=ISOMITTED(argument)",
    "WRAPROWS": "=WRAPROWS(vector, wrap_count, [pad_with])",
    "WRAPCOLS": "=WRAPCOLS(vector, wrap_count, [pad_with])",
    "TOROW": "=TOROW(array, [ignore], [scan_by_column])",
    "TOCOL": "=TOCOL(array, [ignore], [scan_by_column])",
    "EXPAND": "=EXPAND(array, rows, [columns], [pad_with])",
    "TEXTSPLIT": "=TEXTSPLIT(text, col_delimiter, [row_delimiter])",
    "TEXTBEFORE": "=TEXTBEFORE(text, delimiter, [instance_num])",
    "TEXTAFTER": "=TEXTAFTER(text, delimiter, [instance_num])",
    "LOOKUP": "=LOOKUP(lookup_value, lookup_vector, [result_vector])",
    "FORMULATEXT": "=FORMULATEXT(reference)",
    "GETPIVOTDATA": "=GETPIVOTDATA(data_field, pivot_table, [field1, item1], ...)",
    "AREAS": "=AREAS(reference)",
    "DROP": "=DROP(array, rows, [columns])",
    "TAKE": "=TAKE(array, rows, [columns])",
    "CHOOSECOLS": "=CHOOSECOLS(array, col_num1, [col_num2], ...)",
    "CHOOSEROWS": "=CHOOSEROWS(array, row_num1, [row_num2], ...)",
    "VSTACK": "=VSTACK(array1, [array2], ...)",
    "HSTACK": "=HSTACK(array1, [array2], ...)",
    "REPT": "=REPT(text, number_times)",
    "CHAR": "=CHAR(number)",
    "CODE": "=CODE(text)",
    "UNICHAR": "=UNICHAR(number)",
    "UNICODE": "=UNICODE(text)",
    "NUMBERVALUE": "=NUMBERVALUE(text, [decimal_separator], [group_separator])",
    "DOLLAR": "=DOLLAR(number, [decimals])",
    "FIXED": "=FIXED(number, [decimals], [no_commas])",
    "ASC": "=ASC(text)",
    "JIS": "=JIS(text)",
    "BAHTTEXT": "=BAHTTEXT(number)",
    "PHONETIC": "=PHONETIC(reference)",
    "TIME": "=TIME(hour, minute, second)",
    "DATEVALUE": "=DATEVALUE(date_text)",
    "TIMEVALUE": "=TIMEVALUE(time_text)",
    "DAYS": "=DAYS(end_date, start_date)",
    "DAYS360": "=DAYS360(start_date, end_date, [method])",
    "YEARFRAC": "=YEARFRAC(start_date, end_date, [basis])",
    "ISOWEEKNUM": "=ISOWEEKNUM(date)",
    "WORKDAY.INTL": "=WORKDAY.INTL(start_date, days, [weekend], [holidays])",
    "NETWORKDAYS.INTL": "=NETWORKDAYS.INTL(start_date, end_date, [weekend], [holidays])",
    "ISFORMULA": "=ISFORMULA(reference)",
    "ISLOGICAL": "=ISLOGICAL(value)",
    "ISREF": "=ISREF(value)",
    "ISNONTEXT": "=ISNONTEXT(value)",
    "TYPE": "=TYPE(value)",
    "N": "=N(value)",
    "NA": "=NA()",
    "ERROR.TYPE": "=ERROR.TYPE(error_val)",
    "SHEET": "=SHEET([value])",
    "SHEETS": "=SHEETS([reference])",
    "CELL": "=CELL(info_type, [reference])",
    "INFO": "=INFO(type_text)",
    "T": "=T(value)",
    "STDEV.S": "=STDEV.S(number1, [number2], ...)",
    "STDEV.P": "=STDEV.P(number1, [number2], ...)",
    "VAR.S": "=VAR.S(number1, [number2], ...)",
    "VAR.P": "=VAR.P(number1, [number2], ...)",
    "PERCENTILE.INC": "=PERCENTILE.INC(array, k)",
    "PERCENTILE.EXC": "=PERCENTILE.EXC(array, k)",
    "QUARTILE.INC": "=QUARTILE.INC(array, quart)",
    "QUARTILE.EXC": "=QUARTILE.EXC(array, quart)",
    "RANK.AVG": "=RANK.AVG(number, ref, [order])",
    "PERCENTRANK.INC": "=PERCENTRANK.INC(array, x, [significance])",
    "MODE.SNGL": "=MODE.SNGL(number1, [number2], ...)",
    "MODE.MULT": "=MODE.MULT(number1, [number2], ...)",
    "FREQUENCY": "=FREQUENCY(data_array, bins_array)",
    "CORREL": "=CORREL(array1, array2)",
    "COVARIANCE.P": "=COVARIANCE.P(array1, array2)",
    "FORECAST.LINEAR": "=FORECAST.LINEAR(x, known_y's, known_x's)",
    "TREND": "=TREND(known_y's, [known_x's], [new_x's], [const])",
    "GROWTH": "=GROWTH(known_y's, [known_x's], [new_x's], [const])",
    "LINEST": "=LINEST(known_y's, [known_x's], [const], [stats])",
    "SLOPE": "=SLOPE(known_y's, known_x's)",
    "PMT": "=PMT(rate, nper, pv, [fv], [type])",
    "FV": "=FV(rate, nper, pmt, [pv], [type])",
    "PV": "=PV(rate, nper, pmt, [fv], [type])",
    "NPV": "=NPV(rate, value1, [value2], ...)",
    "IRR": "=IRR(values, [guess])",
    "RATE": "=RATE(nper, pmt, pv, [fv], [type], [guess])",
    "NPER": "=NPER(rate, pmt, pv, [fv], [type])",
    "IPMT": "=IPMT(rate, per, nper, pv, [fv], [type])",
    "PPMT": "=PPMT(rate, per, nper, pv, [fv], [type])",
    "CUMIPMT": "=CUMIPMT(rate, nper, pv, start_period, end_period, type)",
    "CUMPRINC": "=CUMPRINC(rate, nper, pv, start_period, end_period, type)",
    "SLN": "=SLN(cost, salvage, life)",
    "DB": "=DB(cost, salvage, life, period, [month])",
    "DDB": "=DDB(cost, salvage, life, period, [factor])",
    "XNPV": "=XNPV(rate, values, dates)",
    "XIRR": "=XIRR(values, dates, [guess])",
    "DSUM": "=DSUM(database, field, criteria)",
    "DCOUNT": "=DCOUNT(database, field, criteria)",
    "DAVERAGE": "=DAVERAGE(database, field, criteria)",
    "DMAX": "=DMAX(database, field, criteria)",
}

INTENT_MAP = {
    "배열": ["동적 배열", "여러 값", "스필"],
    "누적": ["누계", "차례대로 계산"],
    "텍스트": ["문자", "글자"],
    "날짜": ["일자", "기간"],
    "시간": ["시각", "시분초"],
    "오류": ["에러", "오류 확인"],
    "수식": ["공식", "계산식"],
    "순위": ["랭킹", "등수"],
    "분산": ["흩어짐", "통계 분석"],
    "재무": ["대출", "투자", "현금흐름"],
    "조건": ["조건부", "기준에 맞는"],
    "피벗": ["피벗테이블", "요약표"],
    "참조": ["셀 참조", "주소"],
    "조회": ["찾기", "검색"],
    "반환": ["결과", "값 가져오기"],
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
    appended = [make_item(*row) for row in ROWS]
    combined = existing + appended

    block = "const FUNCTION_ITEMS = " + json.dumps(combined, ensure_ascii=False, indent=6) + ";"
    html = re.sub(r"const FUNCTION_ITEMS = \[[\s\S]*?\];", lambda _: block, html, count=1)
    TARGET_HTML.write_text(html, encoding="utf-8")

    print(json.dumps({
        "existing": len(existing),
        "added": len(appended),
        "total": len(combined),
        "first_added": appended[0],
        "last_added": appended[-1],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
