[작전 메모]

- 시연 핵심 기능 3가지:
  - 거래 내역 (`/api/trades`)
  - 종목별 손익 (`/api/summary`)
  - 월별 보고서 (`/api/report/monthly`)

- 이미 동작하는 것:
  - `importers.py`의 `load_all_trades()`가 3개 증권사 CSV를 공통 형식으로 합침
  - `app.py`의 `api_trades()`가 거래 내역을 API로 제공
  - 화면은 `app.py`의 `index()`가 `templates/index.html`을 렌더링함. 실제 화면 동작은 별도 확인 필요

- 의심되는 곳 (파일/함수):
  - `importers.py`의 `load_broker()`: CSV 열 이름·날짜 형식·매매 구분값이 예상과 다르면 읽기 실패 가능
  - `importers.py`의 `_to_number()`, `load_broker()`: 쉼표 포함 금액 등 숫자 표기 변환 실패 가능, 소수 수량은 잘릴 수 있음
  - `analysis.py`의 `summarize_by_symbol()`: 수량을 고려하지 않은 평균 단가로 손익 계산
  - `report.py`의 `build_monthly_report()`: 미구현 상태라 월별 보고서 API 호출 시 오류 발생