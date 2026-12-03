import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Body parts: (column, legend label, and color)
BODY = [
    ("head", "Head", "#FF0000"),        # Red
    ("left", "Left Hand", "#00FF00"),   # Green
    ("right", "Right Hand", "#0000FF"), # Blue
]


def load_csv(data_path, result=None, attempt=None):
    
    # Load the dataset
    df = pd.read_csv(data_path)

    columns = [f"{body}_pos_{axis}" for body, _, _ in BODY for axis in "xyz"]
    df = df[["attempt"] + columns]

    print(df.head())
    return df


def plot_positions_3d(df):
    sns.set_theme(style="whitegrid")

    fig = plt.figure(figsize=(8, 10))
    ax = fig.add_subplot(projection="3d")

    for body, label, color in BODY:
        x = df[f"{body}_pos_x"]
        y = df[f"{body}_pos_z"]
        z = df[f"{body}_pos_y"]
        ax.scatter(x, y, z, color=color, s=8, label=label)

    # Same scale on every axis
    xs = df[[f"{p}_pos_x" for p, _, _ in BODY]].to_numpy().ravel()
    ys = df[[f"{p}_pos_z" for p, _, _ in BODY]].to_numpy().ravel()
    zs = df[[f"{p}_pos_y" for p, _, _ in BODY]].to_numpy().ravel()
    spans = [max(np.nanmax(v) - np.nanmin(v), 0.01) for v in (xs, ys, zs)]
    ax.set_box_aspect(spans)

    ax.set_xlabel("X")
    ax.set_ylabel("Z")
    ax.set_zlabel("Y")
    ax.set_title("Total Head and Hands Positions for Attempt (Meters)", pad=60)
    ax.legend(loc="upper left", frameon=True, markerscale=3)

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    data_path = "play_2026-12-02_22-10-14.csv"
    df = load_csv(data_path, result=None)
    plot_positions_3d(df)