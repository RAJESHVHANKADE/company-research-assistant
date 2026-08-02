from pydantic import BaseModel
from typing import Optional


class ResearchRequest(BaseModel):
    query: str
    model: Optional[str] = "google/gemini-2.5-flash"