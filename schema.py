# schema.py

from pydantic import BaseModel
from typing import Optional

class AgentResponse(BaseModel):
    thought: str
    tool: Optional[str]
    input: Optional[str]
    final_answer: Optional[str]