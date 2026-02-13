from statistics import fmean
from typing import Iterable


def compute_statistics(data: list[float] | Iterable[float]):
    # Convert to list to ensure len is available and to support any iterable
    values = list(data)
    if not values:
        return {"mean": 0.0, "count": 0}
    mean = float(fmean(values))
    return {
        "mean": mean,
        "count": len(values)
    }
