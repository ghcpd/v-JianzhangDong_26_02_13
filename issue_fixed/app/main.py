from fastapi import FastAPI
from app.processor import compute_statistics
from app.models import ProcessResponse

app = FastAPI()


@app.post("/process", response_model=ProcessResponse)
def process_data(data: list[float]):
    result = compute_statistics(data)
    return result
