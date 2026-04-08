from pydantic import BaseModel
from typing import Dict

class Observation(BaseModel):
    step: int
    missing_values: float
    duplicates: float
    outliers: float
    num_features: int
    correlation_score: float
    accuracy: float

class Action(BaseModel):
    action_type: str

class Reward(BaseModel):
    value: float
    breakdown: Dict[str, float]