import pandas as pd

def compute_kpis(df):
    kpis = {}

    # On-time delivery rate
    total_orders = len(df)
    late_orders = len(df[df['late_delivery_risk'] == 1])
    kpis['on_time_delivery_rate'] = round((1 - late_orders / total_orders) * 100, 2)

    # Average shipping delay
    df['shipping_delay'] = df['actual_shipping_days'] - df['scheduled_shipping_days']
    kpis['avg_shipping_delay'] = round(df['shipping_delay'].mean(), 2)

    # Total sales
    kpis['total_sales'] = round(df['sales'].sum(), 2)

    # Total profit
    kpis['total_profit'] = round(df['profit'].sum(), 2)

    # Profit margin
    kpis['profit_margin'] = round((df['profit'].sum() / df['sales'].sum()) * 100, 2)

    # Average order quantity
    kpis['avg_order_quantity'] = round(df['quantity'].mean(), 2)

    return kpis