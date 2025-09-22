import numpy as np
from pydantic import BaseModel

class SPEIRequest(BaseModel):
    lat: float
    lon: float
    months: int = 24

def get_spei(req: SPEIRequest):
    """Generate dummy SPEI values in range [-2, 2]"""
    dummy_values = np.round(np.random.uniform(-2, 2, req.months), 2).tolist()
    return {"values": dummy_values}
