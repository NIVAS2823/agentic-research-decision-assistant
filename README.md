# Agentic Research & Decision Assistant

A production-oriented agentic AI system built with LangChain that autonomously researches a topic, analyzes trends, and produces business-ready strategic recommendations, with **full LangSmith observability.

This project is designed as an educational yet production-grade reference for building tool-calling agents without LangGraph, following real-world MLOps and backend best practices.

Project Overview

The system answers complex research questions such as:

> *"How agentic AI changes go-to-market strategy for B2B SaaS"*

by autonomously executing a strict reasoning pipeline**:

1. Research – Retrieve up-to-date information using a search tool
2. Analyze – Extract trends, risks, and opportunities
3. Decide – Produce business impact and actionable recommendations

All agent behavior, tool usage, and LLM calls are fully traced using LangSmith.

---
 ✨ Key Features

* ✅ Tool-calling agent using `AgentExecutor`
* ✅ Modular architecture (tools, agent, schemas, execution)
* ✅ Strict step-by-step reasoning (Research → Analyze → Decide)
* ✅ Full LangSmith observability (runs, tools, latency, tokens)
* ✅ Production-grade logging (Python `logging`)
* ✅ Typed outputs using Pydantic
* ❌ No LangGraph / LangFlow (intentionally)



## 🏗️ Project Structure

agentic-research-decision-assistant/
├── agent.py          # Agent setup using create_tool_calling_agent
├── tools.py          # Search, Analysis, and Decision tools
├── schemas.py        # Pydantic output schemas
├── main.py           # Main execution entrypoint
├── requirements.txt  # Dependencies
├── .env              # Environment variables (not committed)
└── README.md         # Project documentation



🔧 Tech Stack

* Python 3.10+
* LangChain
* langchain-openai
* langchain-google-genai
* langchain-groq
* Tavily Search API (or mock fallback)
* LangSmith (tracing & observability)
* Pydantic
* python-dotenv

⚙️ Environment Setup

Create a `.env` file:

```env
OPENAI_API_KEY=your_openai_key
TAVILY_API_KEY=your_tavily_key
LANGCHAIN_API_KEY=your_langsmith_key
LANGCHAIN_TRACING_V2=true
LANGCHAIN_PROJECT=Agentic-Assignment
LOG_LEVEL=INFO
```

Install dependencies:

bash
pip install -r requirements.txt
```

## ▶️ Running the Project

bash
python main.py

Example input:

How agentic AI changes go-to-market strategy for B2B SaaS


Example output:

{
  "summary": "Agentic AI is transforming B2B SaaS go-to-market strategies...",
  "key_trends": [
    "Shift toward usage based and outcome-based pricing",
    "Increased adoption of autonomous agents"
  ],
  "business_impact": "Traditional SaaS revenue models may face disruption",
  "recommended_actions": [
    "Pilot outcome-based pricing",
    "Invest in agent observability"
  ]
}


🔍 LangSmith Observability

This project enables full LangSmith tracing:

* Agent reasoning steps
* Tool invocations
* Tool inputs & outputs
* Token usage
* Latency per call

### How to Inspect Traces

1. Go to [https://smith.langchain.com](https://smith.langchain.com)
2. Open the project: Agentic-Assignment
3. Click a run to inspect:

   * `research_search`
   * `analyze_trends`
   * `make_decision`

This allows debugging agent behavior without adding console noise.


## 🪵 Logging & Debugging

The system uses Python logging with a configurable log level.

Enable debug mode:

LOG_LEVEL=DEBUG python main.py


Debug logs include:

* Tool execution order
* Intermediate step extraction
* Structured output assembly

LangSmith handles deep tracing; logs are kept clean and minimal.

---

 ⚠️ Known Limitations

* Analysis and decision tools are currently optimized for AI / SaaS domains
* Non-AI topics may produce semantically weaker recommendations
* Tavily search may emit deprecation warnings (non-blocking)

These are intentional tradeoffs for clarity and educational focus.

 🚧 Future Improvements

* Domain-agnostic analysis via LLM-based trend extraction
* Multi-agent specialization (Research / Analysis / Decision agents)
* Cost-aware decision optimization
* Caching and retrieval augmentation
* API deployment (FastAPI)


📌 Assignment Alignment

This project satisfies all assignment constraints:

* ✔ LangChain agents (tool-calling)
* ✔ No LangGraph / LangFlow
* ✔ Backend-only Python
* ✔ Full LangSmith observability
* ✔ Clean, modular, production-ready code

