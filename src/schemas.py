from pydantic import BaseModel, Field
from typing import Optional


class AdMetadata(BaseModel):
    filename: str
    industry: str
    brand: str
    days_running: int = Field(ge=0)


class AdAnalysis(BaseModel):
    hook: str
    format: str
    feeling: str
    offer: str
    proof: str
    principle: str
    principle_label: Optional[str] = None


class AnalyzedAd(BaseModel):
    metadata: AdMetadata
    analysis: AdAnalysis