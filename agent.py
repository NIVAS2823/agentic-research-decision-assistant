"""
Agent setup for the AI Research & Decision Assistant.
"""

from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_classic.agents import create_tool_calling_agent,AgentExecutor

from tools import search_tool, analysis_tool, decision_tool

from dotenv import load_dotenv


load_dotenv()


def build_agent() -> AgentExecutor:
    """
    Builds and returns an AgentExecutor configured with tools and system logic.
    """

    fallback_llm = ChatOpenAI(
        model="gpt-4o",
        temperature=0
    )

    secondary_llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0
    )

    primary_llm  = ChatGroq(
        model="llama-3.3-70b-versatile", 
        temperature=0
    )

    resilient_llm = primary_llm.with_fallbacks([secondary_llm,fallback_llm])

    system_prompt = """
You are an AI Research & Decision Assistant.

You MUST follow this process:
1. ALWAYS call `research_search` first.
2. ALWAYS pass the search results into `analyze_trends`.
3. ALWAYS pass the analysis into `make_decision`.

You are NOT allowed to answer directly.
You MUST use tools for every step.

Return your final answer ONLY after all tools have been used.
"""

    prompt = ChatPromptTemplate.from_messages(
        [
            ("system", system_prompt),
            ("human", "{input}"),
            ("placeholder", "{agent_scratchpad}")
        ]
    )

    tools = [search_tool, analysis_tool, decision_tool]

    agent = create_tool_calling_agent(
        llm=resilient_llm,
        tools=tools,
        prompt=prompt
    )

    return AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=False,
        handle_parsing_errors=True,
        return_intermediate_steps=True
    )
