
from pydantic import BaseModel
from typing import Dict, List

class GraphRunRequest(BaseModel):
    initial_state: Dict

class RunResponse(BaseModel):
    final_state: Dict
    logs: List[str]
