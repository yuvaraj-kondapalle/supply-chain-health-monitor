import duckdb
import pandas as pd

def load_data():
    conn = duckdb.connect()
    
    df = conn.execute("""
        SELECT
            "Order Id" as order_id,
            "order date (DateOrders)" as order_date,
            "Customer Segment" as customer_segment,
            "Product Name" as product_name,
            "Category Name" as category_name,
            "Order Region" as order_region,
            "Order Country" as order_country,
            "Sales" as sales,
            "Order Profit Per Order" as profit,
            "Order Item Quantity" as quantity,
            "Days for shipping (real)" as actual_shipping_days,
            "Days for shipment (scheduled)" as scheduled_shipping_days,
            "Delivery Status" as delivery_status,
            "Late_delivery_risk" as late_delivery_risk
        FROM read_csv_auto('DataCoSupplyChainDataset.csv', encoding='CP1252')
    """).df()
    
    conn.close()
    return df