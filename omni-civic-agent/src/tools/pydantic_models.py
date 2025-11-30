# src/tools/pydantic_models.py
from pydantic import BaseModel, Field
from typing import List, Literal

class CivicNotice(BaseModel):
    """Structured output for a simplified civic notice."""
    title: str = Field(description="A concise, citizen-friendly title for the notice.")
    policy_area: Literal["Zoning/Development", "Education/Schools", "Health/Safety", "General"] = Field(
        description="The primary category of the notice."
    )
    summary: str = Field(description="A 3-4 sentence plain-language summary of the change. Must not use jargon.")
    action_required: bool = Field(description="True if citizens need to attend a meeting, submit a comment, or take immediate action.")
    key_dates: List[str] = Field(description="A list of important dates (e.g., meeting date, public comment deadline) in YYYY-MM-DD format.")
    original_url: str = Field(description="The source URL for the raw, complex document.")
    urgency_level: Literal["High", "Medium", "Low"] = Field(
        description="The urgency level based on impact and action required. High for mandatory action or immediate safety."
    )