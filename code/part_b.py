import sys
sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import welch_test, fmt
from part_a import build_clean_orders


def summarise(df, key_col):
    orders = df.groupby(key_col)["order_id"].count()
    on_time_pct = df.groupby(key_col)["on_time"].mean() * 100
    mean_delivery_min = df.groupby(key_col)["delivery_min"].mean()
    table = pd.DataFrame({
        "orders": orders,
        "on_time_pct": on_time_pct,
        "mean_delivery_min": mean_delivery_min,
    })
    table = table.sort_values(by="on_time_pct", ascending=True)
    return table


def run_part_b():
    df, _, _ = build_clean_orders()
    df = df.copy()
    df["cell"] = df["cluster"] + " | " + df["band"]

    cell_table = summarise(df, "cell")
    cell_table = cell_table[cell_table["orders"] >= 150]
    band_table = summarise(df, "band")
    category_table = summarise(df, "category")
    cluster_table = summarise(df, "cluster")

    os.makedirs("outputs", exist_ok=True)
    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    band_table.to_csv("outputs/part_b_band_table.csv", index_label="band", float_format="%.4f")
    category_table.to_csv("outputs/part_b_category_table.csv", index_label="category", float_format="%.4f")
    cluster_table.to_csv("outputs/part_b_cluster_table.csv", index_label="cluster", float_format="%.4f")

    b1 = cell_table.index[0]
    b2 = cell_table.index[1]
    b3 = cell_table.index[2]
    b4 = cell_table.index[3]
    bottlenecks = [b1, b2, b3]

    mask_bn = df["cell"].isin(bottlenecks)
    bottleneck_orders = int(mask_bn.sum())

    # Test 1: a = non-bottleneck orders, b = bottleneck orders
    t1_a = df.loc[~mask_bn, "delivery_min"]
    t1_b = df.loc[mask_bn, "delivery_min"]
    t1_ma, t1_mb, t1_t, t1_df, t1_p = welch_test(t1_a, t1_b)
    t1_reject = bool(t1_p < 0.05)

    # Test 2: a = Thane orders, b = Powai orders
    t2_a = df.loc[df["cluster"] == "Thane", "delivery_min"]
    t2_b = df.loc[df["cluster"] == "Powai", "delivery_min"]
    t2_ma, t2_mb, t2_t, t2_df, t2_p = welch_test(t2_a, t2_b)
    t2_reject = bool(t2_p < 0.05)

    results = {
        "cells_with_150_or_more": int(len(cell_table)),
        "bottleneck_1": b1,
        "bottleneck_1_on_time_pct": float(cell_table.loc[b1, "on_time_pct"]),
        "bottleneck_2": b2,
        "bottleneck_2_on_time_pct": float(cell_table.loc[b2, "on_time_pct"]),
        "bottleneck_3": b3,
        "bottleneck_3_on_time_pct": float(cell_table.loc[b3, "on_time_pct"]),
        "fourth_lowest_cell": b4,
        "fourth_lowest_on_time_pct": float(cell_table.loc[b4, "on_time_pct"]),
        "lowest_band": band_table.index[0],
        "lowest_band_on_time_pct": float(band_table.loc[band_table.index[0], "on_time_pct"]),
        "lowest_category": category_table.index[0],
        "lowest_category_on_time_pct": float(category_table.loc[category_table.index[0], "on_time_pct"]),
        "lowest_cluster": cluster_table.index[0],
        "lowest_cluster_on_time_pct": float(cluster_table.loc[cluster_table.index[0], "on_time_pct"]),
        "bottleneck_orders": bottleneck_orders,
        "test1_mean_a": float(t1_ma),
        "test1_mean_b": float(t1_mb),
        "test1_t": float(t1_t),
        "test1_df": float(t1_df),
        "test1_p_one_tail": float(t1_p),
        "test1_reject_h0": t1_reject,
        "test2_mean_a": float(t2_ma),
        "test2_mean_b": float(t2_mb),
        "test2_t": float(t2_t),
        "test2_df": float(t2_df),
        "test2_p_one_tail": float(t2_p),
        "test2_reject_h0": t2_reject,
    }

    with open("outputs/part_b_results.txt", "w") as f:
        for k, v in results.items():
            f.write(f"{k} = {fmt(v)}\n")

    print("=== outputs/part_b_results.txt ===")
    for k, v in results.items():
        print(f"{k} = {fmt(v)}")


if __name__ == "__main__":
    run_part_b()
