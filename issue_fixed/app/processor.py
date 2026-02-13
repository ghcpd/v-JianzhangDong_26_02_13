import pandas as pd
import numpy as np


def compute_statistics(data: list[float]):
    df = pd.DataFrame(data, columns=["value"])
    mean = float(np.mean(df["value"]))
    return {
        "mean": mean,
        "count": len(df)
    }
