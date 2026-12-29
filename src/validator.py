
import pandas as pd

REQUIRED_COLUMNS = [
    'date',
    'product',
    'quantity',
    'unit_price'
]


def validate_sales_data(df):
    errors = []

    # データが空か確認
    if df.empty:
        errors.append('データが空です')
        return errors
    
    # 必要な列があるか確認
    missing = [
        col for col in REQUIRED_COLUMNS
        if col not in df.columns
    ]

    if missing:
        errors.append(
            f'必要な列がありません: {missing}'
        )
        return errors

    # 空欄チェック
    if df[REQUIRED_COLUMNS].isnull().any().any():
        errors.append('空欄のデータがあります')

    # 日付チェック
    dates = pd.to_datetime(
        df['date'].dropna(), errors='coerce'
    )

    if dates.isnull().any():
        errors.append('日付形式が正しくありません')

    # 数量チェック
    quantity = pd.to_numeric(
        df['quantity'].dropna(), errors='coerce'
    )

    if quantity.isnull().any():
        errors.append('数量が数値ではありません')
    elif (quantity <= 0).any():
        errors.append('数量は0より大きくしてください')
    elif (quantity % 1 != 0).any():
        errors.append('数量は整数にしてください')

    # 単価チェック
    price = pd.to_numeric(
        df['unit_price'].dropna(), errors='coerce'
    )

    if price.isnull().any():
        errors.append('単価が数値ではありません')
    elif (price < 0).any():
        errors.append('単価は0以上にしてください')

    return errors