"""Deterministic KPI calculations. The LLM never calculates these metrics."""
import pandas as pd


def _summary(frame: pd.DataFrame) -> dict:
    if frame.empty:
        return {"orders": 0, "avg_pick_min": None, "avg_pack_min": None,
                "avg_transit_min": None, "avg_total_min": None, "sla_breach_rate_pct": None}
    return {
        "orders": int(len(frame)),
        "avg_pick_min": round(float(frame["Pick_Time_Min"].mean()), 2),
        "avg_pack_min": round(float(frame["Pack_Time_Min"].mean()), 2),
        "avg_transit_min": round(float(frame["Transit_Time_Min"].mean()), 2),
        "avg_total_min": round(float(frame["Total_Delivery_Min"].mean()), 2),
        "sla_breach_rate_pct": round(float(frame["SLA_Breach"].mean() * 100), 2),
    }


def calculate_kpis(delivery_data: pd.DataFrame, store_id: str | None = None) -> dict:
    """Calculate overall, evening-peak and non-peak metrics for a selected store."""
    frame = delivery_data.copy()
    if store_id and store_id != "All stores":
        frame = frame[frame["Store_ID"] == store_id]

    evening = frame[frame["Is_Evening_Peak"]]
    other_hours = frame[~frame["Is_Evening_Peak"]]
    return {
        "store": store_id or "All stores",
        "overall": _summary(frame),
        "evening_peak_19_to_21": _summary(evening),
        "other_hours": _summary(other_hours),
        "evening_order_share_pct": round(float(len(evening) / len(frame) * 100), 2) if len(frame) else None,
        "order_count": int(len(frame)),
    }


def build_hourly_summary(delivery_data: pd.DataFrame, store_id: str | None = None) -> pd.DataFrame:
    frame = delivery_data.copy()
    if store_id and store_id != "All stores":
        frame = frame[frame["Store_ID"] == store_id]
    if frame.empty:
        return pd.DataFrame(columns=["Order_Hour", "Orders", "Avg_Total_Delivery_Min", "SLA_Breach_Rate_Pct"])
    return (frame.groupby("Order_Hour", as_index=False)
            .agg(Orders=("Order_ID", "count"),
                 Avg_Total_Delivery_Min=("Total_Delivery_Min", "mean"),
                 SLA_Breach_Rate_Pct=("SLA_Breach", "mean"))
            .assign(Avg_Total_Delivery_Min=lambda x: x["Avg_Total_Delivery_Min"].round(2),
                    SLA_Breach_Rate_Pct=lambda x: (x["SLA_Breach_Rate_Pct"] * 100).round(2)))
