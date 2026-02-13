from app.processor import compute_statistics


def test_compute_statistics():
    result = compute_statistics([1, 2, 3, 4])
    assert result["mean"] == 2.5
    assert result["count"] == 4
