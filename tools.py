from typing import List,Dict
from langchain.tools import tool
from langchain_community.tools.tavily_search import TavilySearchResults
from pydantic import BaseModel,Field


class SearchInput(BaseModel):
    query : str = Field(...,description="Search Query for retrieving relevant information")


@tool("research_search",args_schema=SearchInput)
def search_tool(query:str)->List[Dict]:
    """
    Retrieves Up-to-date information using Tavily Search API
    """
    try:
        tavily = TavilySearchResults(
            max_results = 5,
            search_depth = "advanced"
        )

        return tavily.invoke(query)
    
    except Exception as e:
        return [{"error":str(e)}]
    
# print(search_tool.invoke({"query": "AI agents SaaS pricing"}))

    

class AnalysisInput(BaseModel):
    research_text:str = Field(...,description="Raw research text collected from search results")

@tool("analyze_trends",args_schema=AnalysisInput)
def analysis_tool(research_text:str)->Dict[str,List[str]]:
    """
    Extract trends,risks and opportunities from research text
    """

    trends = []
    risks = []
    opportunities = []

    text = research_text.lower()

    if "pricing" in text:
        trends.append("Shift toward usage based and outcome-based pricing")

    if "automation" in text or "agent" in text:
        trends.append("Increases adoption of autonomous agents")

    if "cost" in text:
        risks.append("Rising infrastructure and operational costs")

    if "efficiency" in text:
        opportunities.append("Operatioanl efficiency gains via automation")

    
    return {
        "key_trends":trends,
        "risks":risks,
        "opportunities":opportunities
    }

class DecisionInput(BaseModel):
    analysis:Dict[str,List[str]] = Field(...,description="Analyzed trends,risks and opportunities")

@tool("make_decision",args_schema=DecisionInput)
def decision_tool(analysis:Dict[str,List[str]])->Dict[str,List[str] | str]:
    """
     Generates business impact assessment and recommended actions.
    """

    trends = analysis.get("key_trends",[])
    risks = analysis.get("risks",[])
    opportunities = analysis.get("opportunities",[])

    business_impact  = (
        "AI-driven automation and pricing changes may disrupt traditional SaaS revenue models"
    )

    recommendations = []

    if trends:
        recommendations.append("Evaluate flexible and usage-based pricing models.")

    if opportunities:
        recommendations.append("Invest in agent-based automation to improve efficiency.")

    if risks:
        recommendations.append("Monitor infrastructure costs and optimize resource usage.")

    return {
        "business_impact": business_impact,
        "recommended_actions": recommendations
    }
