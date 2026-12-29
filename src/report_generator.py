
from io import BytesIO
import pandas as pd
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
import unicodedata

def generate_excel_report(result):
    details = result['details'].copy()

    details['date'] = pd.to_datetime(
        details['date']
    ).dt.date

    details = details.rename(columns={
        'date':'日付',
        'product':'商品名',
        'quantity':'販売数量',
        'unit_price':'商品単価',
        'sales':'売上金額'
    })

    buffer = BytesIO()

    with pd.ExcelWriter(
        buffer,
        engine="openpyxl"
    ) as writer:

        details.to_excel(
            writer,
            sheet_name="売上明細",
            index=False
        )

        result["product_sales"].to_frame(
            name="売上金額"
        ).rename_axis(
            '商品名'
        ).to_excel(
            writer,
            sheet_name="商品別集計"
        )

        result["monthly_sales"].rename(columns={
            'month':'年月',
            'sales':'売上金額'
        }).to_excel(
            writer,
            sheet_name="月別集計",
            index=False
        )

        # Excelの書式設定
        for sheet_name, worksheet in writer.sheets.items():
            # オートフィルターの設定
            worksheet.auto_filter.ref = worksheet.dimensions

            #見出し行の固定
            worksheet.freeze_panes = 'A2'

            # 罫線の設定
            thin_border = Border(
                left=Side(style="thin", color="D9E2EC"),
                right=Side(style="thin", color="D9E2EC"),
                top=Side(style="thin", color="D9E2EC"),
                bottom=Side(style="thin", color="D9E2EC")
            )

            for row in worksheet.iter_rows():
                for cell in row:
                    cell.border = thin_border
            
            # 金額の表示形式を設定
            for cell in worksheet[1]:
                if cell.value in ["商品単価", "売上金額"]:
                    column_letter = cell.column_letter

                    for row in range(2, worksheet.max_row + 1):
                        worksheet[f"{column_letter}{row}"].number_format = "#,##0"

            # 見出しの書式設定
            for cell in worksheet[1]:
                cell.font = Font(
                    bold=True,
                    color='FFFFFF'
                )

                cell.fill = PatternFill(
                    fill_type='solid',
                    fgColor='24466A'
                )

                cell.alignment = Alignment(
                    horizontal='center',
                    vertical='center'
                )

            worksheet.row_dimensions[1].height = 24


            # 列幅の自動調整
            for column_cells in worksheet.columns:
                max_length = 0
                column_letter = column_cells[0].column_letter

                for cell in column_cells:
                    if cell.value is not None:
                        text = str(cell.value)

                        text_width = sum(
                            2 if unicodedata.east_asian_width(char)
                            in ('F', 'W', 'A') else 1
                            for char in text
                        )
                        max_length = max(max_length, text_width)

                worksheet.column_dimensions[column_letter].width = (
                    max(max_length + 4, 12)
                )

        # 日付列の表示形式を設定
        for sheet_name in ["売上明細", "月別集計"]:
            worksheet = writer.sheets[sheet_name]

            for cell in worksheet[1]:
                if cell.value in ["日付", "年月", "月"]:
                    column_letter = cell.column_letter

                    if sheet_name == '売上明細':
                        date_format = 'yyyy/mm/dd'
                    else:
                        date_format = 'yyyy/mm'
                    
                    for row in range(2, worksheet.max_row + 1):
                        worksheet[f'{column_letter}{row}'].number_format = (
                            date_format
                        )

    buffer.seek(0)

    return buffer.getvalue()
