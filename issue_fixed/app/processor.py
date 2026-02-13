from statistics import fmean
from typing import Iterable, List, Union

try:  # optional, to support environments where pandas/numpy are unavailable
    import pandas as pd  # type: ignore
except ImportError:  # pragma: no cover - exercised via tests without pandas
    pd = None

Number = Union[int, float]


def compute_statistics(data: Iterable[Number]):
    """
    Compute simple stats without requiring heavy deps.

    If pandas is available, we still leverage it; otherwise, fall back to a
    lightweight implementation compatible with Python 3.14.
    """

    # Materialize once for length/reuse
    values: List[float] = [float(x) for x in data]

    if len(values) == 0:
        return {"mean": 0.0, "count": 0}

    # Use pandas if available (optional dependency)
    if pd is not None:
        df = pd.DataFrame(values, columns=["value"])
        mean_value = float(df["value"].mean())
        count_value = len(df)
    else:
        # lightweight fallback using stdlib
        mean_value = float(fmean(values))
        count_value = len(values)

    return {"mean": mean_value, "count": count_value}
