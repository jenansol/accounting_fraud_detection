# this should include the feature extraction techniques i will use to train the model
import pandas as pd
import numpy as np

def create_features(df):
    print("dataframe:",df)
    # we should not modify the original dataset

    df["invoice_date"] = pd.to_datetime(df["invoice_date"])
    df["create_date"] = pd.to_datetime(df["create_date"])
    df["vendor_create_date"] = pd.to_datetime(df["vendor_create_date"])

    df = df.sort_values(["vendor_id", "create_date"])

    df["vendor_age_days"] = (
        df["create_date"] - df["vendor_create_date"]
    ).dt.days

    # avoid negative values
    df["vendor_age_days"] = df["vendor_age_days"].clip(lower=0)

    df["is_new_vendor"] = np.where(df["vendor_age_days"] < 30, 1, 0)

    df["invoice_hour"] = df["create_date"].dt.hour

    # late hour: 10PM–6AM
    df["is_late_hour"] = np.where(
        (df["invoice_hour"] >= 22) | (df["invoice_hour"] <= 6),
        1, 0
    )

    # weekend flag , it should be improved based on the company and the country
    df["is_weekend"] = np.where(
        df["create_date"].dt.weekday >= 5,
        1, 0
    )

    # expanding mean
    df["vendor_avg_past"] = (
        df.groupby("vendor_id")["amount_total"]
        .apply(lambda x: x.shift(1).expanding().mean())
        .reset_index(level=0, drop=True)
    )

    df["vendor_std_past"] = (
        df.groupby("vendor_id")["amount_total"]
        .apply(lambda x: x.shift(1).expanding().std())
        .reset_index(level=0, drop=True)
    )

    df["vendor_avg_past"] = df["vendor_avg_past"].fillna(df["amount_total"])
    df["vendor_std_past"] = df["vendor_std_past"].fillna(1)

    # z-score deviationz
    df["amount_zscore"] = (
        (df["amount_total"] - df["vendor_avg_past"]) /
        (df["vendor_std_past"] + 1)
    )

    def rolling_count(group):
        group = group.set_index("create_date")
        return group["invoice_id"].rolling("30D").count()

    rolling_series = (
        df.groupby("vendor_id")
        .apply(rolling_count)
        .reset_index(level=0, drop=True)
    )

    # df["rolling_30d_count"] = rolling_series.reset_index(drop=True)
    #
    # df["high_frequency"] = (df["rolling_30d_count"] > 10).astype(int)
    #
    # df["high_frequency"] = np.where(
    #     df["rolling_30d_count"] > 10,
    #     1, 0
    # )   comment this until I have large dataset


    df["is_round_amount"] = np.where(
        df["amount_total"] % 100 == 0,
        1, 0
    )

    feature_columns = [
        "amount_total",
        "vendor_age_days",
        "is_new_vendor",
        "is_late_hour",
        "is_weekend",
        "amount_zscore",
        # "rolling_30d_count",
        # "high_frequency",
        "is_round_amount"
    ]

    return df[feature_columns]
