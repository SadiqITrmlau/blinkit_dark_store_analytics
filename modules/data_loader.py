"""Load and validate the Blinkit project CSV files."""
from pathlib import Path
import pandas as pd

PROJECT_ROOT = Path(__file__).resolve().parents[1]
REQUIRED_COLUMNS = {
    "Orders.csv": {"Order_ID", "Store_ID", "Order_Timestamp", "Total_Amount", "Order_Status"},
    "Deliveries.csv": {"Order_ID", "Picked_Timestamp", "Dispatched_Timestamp", "Delivered_Timestamp", "Distance_km"},
    "Inventory.csv": {"SKU_ID", "Store_ID", "Category", "Stock_Quantity", "Daily_Sales_Velocity"},
    "Order_Defects.csv": {"Order_ID", "Defect_Type", "Refund_Amount"},
}


def _read_csv(filename: str) -> pd.DataFrame:
    path = PROJECT_ROOT / filename
    if not path.exists():
        raise FileNotFoundError(f"Could not find {filename}. Keep it in the project root: {PROJECT_ROOT}")
    frame = pd.read_csv(path)
    missing = REQUIRED_COLUMNS[filename] - set(frame.columns)
    if missing:
        raise ValueError(f"{filename} is missing required columns: {', '.join(sorted(missing))}")
    return frame


def load_project_data() -> dict[str, pd.DataFrame]:
    """Return all four source datasets after basic type conversion."""
    orders = _read_csv("Orders.csv")
    deliveries = _read_csv("Deliveries.csv")
    inventory = _read_csv("Inventory.csv")
    defects = _read_csv("Order_Defects.csv")

    orders["Order_Timestamp"] = pd.to_datetime(orders["Order_Timestamp"], errors="coerce")
    for column in ["Picked_Timestamp", "Dispatched_Timestamp", "Delivered_Timestamp"]:
        deliveries[column] = pd.to_datetime(deliveries[column], errors="coerce")

    # Exclude rows with unusable timestamps from time-based analysis; report counts to the app.
    invalid_order_dates = int(orders["Order_Timestamp"].isna().sum())
    invalid_delivery_dates = int(deliveries[["Picked_Timestamp", "Dispatched_Timestamp", "Delivered_Timestamp"]].isna().any(axis=1).sum())

    delivered_orders = orders[orders["Order_Status"].astype(str).str.lower() == "delivered"].copy()
    delivery_data = delivered_orders.merge(deliveries, on="Order_ID", how="inner", validate="one_to_one")
    timestamp_columns = ["Order_Timestamp", "Picked_Timestamp", "Dispatched_Timestamp", "Delivered_Timestamp"]
    delivery_data = delivery_data.dropna(subset=timestamp_columns).copy()

    delivery_data["Pick_Time_Min"] = (delivery_data["Picked_Timestamp"] - delivery_data["Order_Timestamp"]).dt.total_seconds() / 60
    delivery_data["Pack_Time_Min"] = (delivery_data["Dispatched_Timestamp"] - delivery_data["Picked_Timestamp"]).dt.total_seconds() / 60
    delivery_data["Transit_Time_Min"] = (delivery_data["Delivered_Timestamp"] - delivery_data["Dispatched_Timestamp"]).dt.total_seconds() / 60
    delivery_data["Total_Delivery_Min"] = (delivery_data["Delivered_Timestamp"] - delivery_data["Order_Timestamp"]).dt.total_seconds() / 60
    delivery_data["Order_Hour"] = delivery_data["Order_Timestamp"].dt.hour
    delivery_data["Is_Evening_Peak"] = delivery_data["Order_Hour"].between(19, 21)
    delivery_data["SLA_Breach"] = delivery_data["Total_Delivery_Min"] > 10

    # Negative intervals indicate invalid source chronology and are not used in KPI calculations.
    duration_columns = ["Pick_Time_Min", "Pack_Time_Min", "Transit_Time_Min", "Total_Delivery_Min"]
    invalid_duration = delivery_data[duration_columns].lt(0).any(axis=1)
    invalid_duration_count = int(invalid_duration.sum())
    delivery_data = delivery_data.loc[~invalid_duration].copy()

    return {
        "orders": orders,
        "deliveries": deliveries,
        "inventory": inventory,
        "defects": defects,
        "delivery_data": delivery_data,
        "data_quality": {
            "invalid_order_timestamps": invalid_order_dates,
            "invalid_delivery_timestamps": invalid_delivery_dates,
            "negative_duration_rows_excluded": invalid_duration_count,
        },
    }
