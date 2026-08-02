from pydantic import BaseModel
from typing import Optional, Dict, Any


class ResearchResponse(BaseModel):

    success: bool

    message: str

    company_name: Optional[str] = None

    report: Optional[Dict[str, Any]] = None