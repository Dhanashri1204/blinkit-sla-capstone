import sys
sys.path.insert(0, ".")

import os
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt
import pandas as pd


CLUSTER_MAP = {
    "andheri": "Andheri",
    "andheri w": "Andheri",
    "powai": "Powai",
    "thane": "Thane",
    "koramangala": "Koramangala",
    "kormangala": "Koramangala",
    "whitefield": "Whitefield",
    "white field": "Whitefield",
    "hsr": "HSR Layout",
    "hsr layout": "HSR Layout",
}


def clean_cluster(val):
    key = str(val).strip().lower()
    if key not in CLUSTER_MAP:
        raise ValueError(f"Unrecognized cluster spelling: {val!r}")
    return CLUSTER_MAP[key]


def clean_category(val):
    return str(val).strip().lower().replace(" and ", " & ").title()


def extract_hour(ts):
    return int(ts[11:13])


def hour_to_band(h):
    if 6 <= h <= 10:
        return "Morning"
    if 11 <= h <= 14:
        return "Lunch"
    if 15 <= h <= 18:
        return "Afternoon"
    if 19 <= h <= 22:
        return "Evening"
    raise ValueError(f"Hour out of expected range: {h}")


def build_clean_orders(raw_path="data/orders_raw.csv"):
    """Load, audit, and clean orders_raw.csv according to the pinned Part A rules.
    Returns (clean_df, results_dict, fingerprint_dict)."""
    df_raw = load_csv(raw_path)
    raw_rows = int(len(df_raw))
    fp = {
        "orders_raw.csv rows": int(len(df_raw)),
        "sum of items": int(df_raw["items"].sum()),
        "sum of store_id": int(df_raw["store_id"].sum()),
    }

    # 1. Drop exact duplicate rows, keeping first occurrence
    df = drop_exact_duplicates(df_raw).copy()
    rows_after_dedupe = int(len(df))
    duplicate_rows = raw_rows - rows_after_dedupe

    # 2. Count defects on de-duplicated table before any replacement
    blank_delivery_min = int(df["delivery_min"].isna().sum())
    impossible_delivery = int((df["delivery_min"] > 90).sum())
    impossible_distance = int((df["distance_km"] > 10).sum())
    distinct_cluster_spellings_before = count_distinct(df["cluster"])
    distinct_category_spellings_before = count_distinct(df["category"])

    # 3. Standardise text columns
    df["cluster"] = df["cluster"].map(clean_cluster)
    df["category"] = df["category"].map(clean_category)
    distinct_cluster_after = count_distinct(df["cluster"])
    distinct_category_after = count_distinct(df["category"])

    # 4. Replace impossible values with median of valid values computed before replacement
    valid_delivery = df["delivery_min"][df["delivery_min"] <= 90]
    valid_distance = df["distance_km"][df["distance_km"] <= 10]
    median_valid_delivery = float(valid_delivery.median())
    median_valid_distance = float(valid_distance.median())

    mask_imp_del = df["delivery_min"] > 90
    mask_imp_dist = df["distance_km"] > 10
    df.loc[mask_imp_del, "delivery_min"] = median_valid_delivery
    df.loc[mask_imp_dist, "distance_km"] = median_valid_distance

    # 5. Drop rows with blank delivery_min
    df = df.dropna(subset=["delivery_min"]).copy()
    rows_clean = int(len(df))

    # 6. Derived columns
    df["order_date"] = pd.to_datetime(df["order_ts"]).dt.normalize()
    df["order_hour"] = df["order_ts"].map(extract_hour)
    df["band"] = df["order_hour"].map(hour_to_band)
    df["on_time"] = (df["delivery_min"] <= 10).astype(int)
    df["on_time_strict"] = (df["delivery_min"] < 10).astype(int)
    df["fruits_veg"] = (df["category"] == "Fruits & Vegetables").astype(int)
    df["evening_peak"] = (df["band"] == "Evening").astype(int)

    distinct_order_dates = count_distinct(df["order_date"])
    orders_mumbai = int((df["city"] == "Mumbai").sum())
    orders_bengaluru = int((df["city"] == "Bengaluru").sum())
    on_time_pct = float(df["on_time"].mean() * 100)
    on_time_pct_strict = float(df["on_time_strict"].mean() * 100)
    mean_delivery_min = float(df["delivery_min"].mean())
    median_delivery_min = float(df["delivery_min"].median())
    fruits_veg_orders = int(df["fruits_veg"].sum())
    evening_peak_orders = int(df["evening_peak"].sum())

    results = {
        "raw_rows": raw_rows,
        "duplicate_rows": duplicate_rows,
        "rows_after_dedupe": rows_after_dedupe,
        "blank_delivery_min": blank_delivery_min,
        "impossible_delivery": impossible_delivery,
        "impossible_distance": impossible_distance,
        "distinct_cluster_spellings_before": distinct_cluster_spellings_before,
        "distinct_category_spellings_before": distinct_category_spellings_before,
        "distinct_cluster_after": distinct_cluster_after,
        "distinct_category_after": distinct_category_after,
        "median_valid_delivery": median_valid_delivery,
        "median_valid_distance": median_valid_distance,
        "rows_clean": rows_clean,
        "distinct_order_dates": distinct_order_dates,
        "orders_mumbai": orders_mumbai,
        "orders_bengaluru": orders_bengaluru,
        "on_time_pct": on_time_pct,
        "on_time_pct_strict": on_time_pct_strict,
        "mean_delivery_min": mean_delivery_min,
        "median_delivery_min": median_delivery_min,
        "fruits_veg_orders": fruits_veg_orders,
        "evening_peak_orders": evening_peak_orders,
    }
    return df, results, fp


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    _, results, fp = build_clean_orders()

    with open("outputs/fingerprint.txt", "w") as f:
        for k, v in fp.items():
            f.write(f"{k} = {fmt(v)}\n")

    with open("outputs/part_a_results.txt", "w") as f:
        for k, v in results.items():
            f.write(f"{k} = {fmt(v)}\n")

    print("=== outputs/fingerprint.txt ===")
    for k, v in fp.items():
        print(f"{k} = {fmt(v)}")
    print("\n=== outputs/part_a_results.txt ===")
    for k, v in results.items():
        print(f"{k} = {fmt(v)}")
