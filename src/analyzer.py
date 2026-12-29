import pandas as pd

def analyze_sales(df):
    data = df.copy()

    data["date"] = pd.to_datetime(data["date"])
    data["quantity"] = pd.to_numeric(
        data["quantity"]
    )
    data["unit_price"] = pd.to_numeric(
        data["unit_price"]
    )

    data["sales"] = (
        data["quantity"] * data["unit_price"]
    )

    total_sales = data["sales"].sum()
    total_quantity = data["quantity"].sum()

    product_sales = (
        data.groupby("product")["sales"]
        .sum()
        .sort_values(ascending=False)
    )

    monthly_sales = (
        data.assign(
            month=data["date"].dt.to_period("M").astype(str)
        )
        .groupby("month")["sales"]
        .sum()
        .reset_index()
    )

    return {
        "total_sales": total_sales,
        "total_quantity": total_quantity,
        "detail_count": len(data),
        "average_unit_price": (
            total_sales / total_quantity
            if total_quantity else 0
        ),
        "product_sales": product_sales,
        "monthly_sales": monthly_sales,
        "details": data
    }