from pydantic import BaseModel
from datetime import datetime


class DataPoint(BaseModel):
    value: float
    timestamp: datetime


class ProcessResponse(BaseModel):
    mean: float
    count: int
