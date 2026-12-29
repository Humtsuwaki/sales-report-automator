import pandas as pd

from src.analyzer import analyze_sales


def test_analyze_sales():

    df = pd.DataFrame({
        "date": [
            "2026-12-01",
            "2026-12-02"
        ],
        "product": [
            "商品A",
            "商品B"
        ],
        "quantity": [2, 3],
        "unit_price": [1000, 2000]
    })

    result = analyze_sales(df)

    assert result["total_sales"] == 8000
    assert result["total_quantity"] == 5
    assert result["detail_count"] == 2