import streamlit as st
import pandas as pd
import plotly.express as px
from io import BytesIO

from src.validator import validate_sales_data
from src.analyzer import analyze_sales
from src.report_generator import generate_excel_report


st.set_page_config(
    page_title="SalesReport Automator",
    page_icon="📊",
    layout="wide"
)

st.title("SalesReport Automator")
st.caption("CSVから売上レポートを自動生成")

uploaded_file = st.file_uploader(
    "売上CSVをアップロード",
    type=["csv"]
)

if uploaded_file is not None:

    raw_data = uploaded_file.getvalue()

    try:
        try:
            try:
                df = pd.read_csv(
                    BytesIO(raw_data),
                    encoding="utf-8-sig"
                )
            except UnicodeDecodeError:
                df = pd.read_csv(
                    BytesIO(raw_data),
                    encoding="cp932"
                )
        except pd.errors.EmptyDataError:
            df = pd.DataFrame()

        errors = validate_sales_data(df)

        if errors:
            st.error("データに問題があります")

            for error in errors:
                st.write(f"- {error}")

        else:
            result = analyze_sales(df)

            st.success("分析が完了しました")

            col1, col2, col3 = st.columns(3)

            col1.metric(
                "総売上",
                f"¥{result['total_sales']:,.0f}"
            )

            col2.metric(
                "販売数量",
                f"{result['total_quantity']:,.0f}"
            )

            col3.metric(
                "取引明細数",
                f"{result['detail_count']:,}"
            )

            st.subheader("月別売上")

            fig = px.bar(
                result["monthly_sales"],
                x="month",
                y="sales",
                title="Monthly Sales"
            )

            fig.update_xaxes(
                dtick = 'M1',
                tickformat = '%Y-%m'
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )

            st.subheader("商品別売上")

            st.dataframe(
                result["product_sales"]
            )

            excel_data = generate_excel_report(
                result
            )

            st.download_button(
                label="Excelレポートをダウンロード",
                data=excel_data,
                file_name="sales_report.xlsx",
                mime=(
                    "application/vnd.openxmlformats-officedocument"
                    ".spreadsheetml.sheet"
                )
            )

    except Exception as e:
        st.error("ファイルを処理できませんでした")
        st.exception(e)
        st.error(str(e))