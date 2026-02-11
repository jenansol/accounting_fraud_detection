import pandas as pd
import numpy as np

def create_features(df):

    df = df.copy()

    # Convert dates
    df["invoice_date"] = pd.to_datetime(df["invoice_date"])
    df["create_date"] = pd.to_datetime(df["create_date"])
    df["vendor_create_date"] = pd.to_datetime(df["vendor_create_date"])

    # Vendor age
    df["vendor_age_days"] = (
        df["invoice_date"] - df["vendor_create_date"]
    ).dt.days

    # Invoice hour
    df["invoice_hour"] = df["create_date"].dt.hour

    # Late night flag
    df["is_late_hour"] = np.where(df["invoice_hour"] >= 22, 1, 0)

    # Weekend flag
    df["is_weekend"] = np.where(
        df["invoice_date"].dt.weekday >= 5, 1, 0
    )

    # Vendor average amount
    vendor_avg = df.groupby("vendor_id")["amount_total"].transform("mean")
    df["amount_deviation"] = df["amount_total"] / (vendor_avg + 1)

    # High frequency vendor (last 30 days)
    df["invoice_month"] = df["invoice_date"].dt.to_period("M")
    monthly_count = df.groupby(
        ["vendor_id", "invoice_month"]
    )["invoice_id"].transform("count")

    df["high_frequency"] = np.where(monthly_count > 10, 1, 0)

    feature_columns = [
        "amount_total",
        "vendor_age_days",
        "is_late_hour",
        "is_weekend",
        "amount_deviation",
        "high_frequency"
    ]

    return df[feature_columns]
