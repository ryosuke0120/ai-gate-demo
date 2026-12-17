def price_with_tax(price):
    """税込み価格を返す（端数の処理を見直し）"""
    return round(price * 1.01)
