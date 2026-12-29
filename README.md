# SalesReport Automator

## Overview
- SalesReport Automatorは、CSV形式の売上データを自動集計・可視化し、Excelレポートとして出力する業務効率化ツールです。手作業による売上集計の負担を軽減し、レポート作成の効率化を目的としています。
## Features
- CSVファイルの読み込み
- 入力データのバリデーション
- 売上金額の自動計算
- 商品別・月別の売上集計
- 集計結果の可視化
- Excelレポートの出力
- Excelレポートの自動書式設定
- Excelレポートのフィルター設定
- Excelレポートの見出し行の固定
## Tech Stack
- Python
- pandas
- Streamlit
- openpyxl
- Plotly
- pytest
## Requirements
- Python 3.10.4
- pip
## Installation
- 仮想環境の作成・有効化を行ったのち以下を実行する
### macOS

Clone the repository:

```bash
git clone https://github.com/Humtsuwaki/sales-report-automator.git
cd sales-report-automator
```

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install dependencies:

```bash
python3 -m pip install -r requirements.txt
```
### Windows (Powershell)

Clone the repository:

```powershell
git clone https://github.com/Humtsuwaki/sales-report-automator.git
cd sales-report-automator
```

Create and activate a virtual environment:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
python -m pip install -r requirements.txt
```

## Usage
Run the following command from the project root directory:

### macOS

```bash
PYTHONPATH=. python3 -m streamlit run src/app.py
```

### Windows (Powershell)

```powershell
$env:PYTHONPATH = "."
python -m streamlit run src/app.py
```

## Testing

Run automated tests:

### macOS

```bash
python3 -m pytest
```

### Windows (Powershell)

```powershell
python -m pytest
```

## CSV Format
- CSVファイルは以下の4列で構成する．

| Column | Description |
|---|---|
| date | 売上日（YYYY-MM-DD） |
| product | 商品名 |
| quantity | 販売数量 |
| unit_price | 商品単価 |

### Validation Rules
- 必須列がすべて存在すること
- データが1行以上存在すること
- 必須項目に欠損値がないこと
- 日付が有効な日付であること
- 販売数量が整数であること
- 販売数量・商品単価が負の値でないこと
- 商品単価が数値であること

Example:

```csv
date,product,quantity,unit_price
2026-12-01,商品A,3,1200
```

## Project Structure
```text
sales-report-automator/
├── docs/
│   └── images/
│       ├── dashboard1.png
│       ├── dashboard2.png
│       └── excel_report.png
├── src/
│   ├── __init__.py
│   ├── app.py
│   ├── analyzer.py
│   ├── report_generator.py
│   └── validator.py
├── tests/
│   ├── test_analyzer.py
│   └── fixtures/
│       ├── empty.csv
│       ├── missing_columns.csv
│       ├── invalid_date.csv
│       ├── invalid_quantity.csv
│       ├── negative_quantity.csv
│       ├── negative_price.csv
│       └── missing_value.csv
├── sales_sample.csv
├── requirements.txt
├── .gitignore
└── README.md
```
- app.py:Streamlit application
- analyzer.py:Sales data analysis and aggregation
- report_generator.py:Excel report generation
- validator.py:CSV data validation
- tests/ :Automated tests
- sales_sample.csv:Sample sales data
- requirements.txt:Project dependencies
## Screenshots
### Dashboard
![Dashboard](docs/images/dashboard1.png)
![Dashboard](docs/images/dashboard2.png)

### Excel Report
![Excel Report](docs/images/excel_report.png)

## Future Improvements
- Support multiple CSV file uploads
- Add month-over-month and year-over-year comparisons
- Add product sales rankings
- Enable Excel export with charts

## License

This project is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.
