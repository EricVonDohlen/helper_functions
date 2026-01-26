import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt


def decile_logit_summary(x, y, x_name="x"):
    # Convert to arrays and drop missing values
    data = pd.DataFrame({"x": x, "y": y}).dropna()
    x = data["x"].astype(float)
    y = data["y"]

    # Compute quantiles
    q = np.quantile(x, np.linspace(0, 1, 11))

    # Ensure unique breaks
    q_unique = np.unique(q)
    if len(q_unique) < 3:
        raise ValueError("Not enough unique values in x to form deciles.")

    # Create decile labels
    labels = [f"D{i}" for i in range(1, len(q_unique))]
    
    # Bin into deciles
    data["decile"] = pd.cut(
        x,
        bins=q_unique,
        include_lowest=True,
        labels=labels
    )

    # Compute summary statistics
    summary = (
        data.groupby("decile")
        .agg(mean_x=("x", "mean"), mean_y=("y", "mean"))
        .reset_index()
    )

    # Compute logit
    summary["logy"] = np.log(summary["mean_y"] / (1 - summary["mean_y"]))

    # Plot
    plt.figure(figsize=(8, 5))
    sns.lineplot(data=summary, x="mean_x", y="logy", marker="o")
    sns.regplot(
        data=summary, x="mean_x", y="logy",
        scatter=False, lowess=True, color="red"
    )
    plt.title(f"Logit Plot of {x_name}")
    plt.xlabel("Mean of X (per decile)")
    plt.ylabel("Logit(mean_y)")
    plt.tight_layout()
    plt.show()

    return summary