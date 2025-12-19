from typing import List
from pydantic import BaseModel,Field

class ResearchSummary(BaseModel):
    """
    High level summary of the researched topic
    """

    summary: str = Field(...,description="Concise executive summary of the research findings")


class TrendAnalysis(BaseModel):
    """
    Extracted trends,risks and opportunities
    """
    key_trends: List[str] = Field(...,description="Major trends identified from the research")

    risks : List[str] = Field(...,description="Potential risks or challenges")

    opportunities : List[str] = Field(...,description="Opportunities arising from the trend")

class BusinessDecision(BaseModel):
    """
    Final Business oriented decision output
    """

    business_impact :str = Field(...,description="Impact the trends on business strategy,pricing or operations")
    recommend_actios :List[str] = Field(...,description="Clear, actionable business recommendations")


class FinalAgentOutput(BaseModel):
    """
    End-to-end structured output returned by the agent
    """

    summary : str
    key_trends : List[str]
    business_impact:str
    recommended_actions:List[str]