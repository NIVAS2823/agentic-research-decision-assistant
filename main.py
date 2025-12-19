import json
import os
import logging
from dotenv import load_dotenv

from agent import build_agent
from schemas import FinalAgentOutput


# --------------------------------------------------
# Environment & Tracing Setup
# --------------------------------------------------
load_dotenv()

# --------------------------------------------------
# Logging Configuration
# --------------------------------------------------
LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO").upper()

logging.basicConfig(
    level=LOG_LEVEL,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
)

logger = logging.getLogger("ai-research-agent")

logger.info("LangSmith Tracing: %s", os.getenv("LANGCHAIN_TRACING_V2"))
logger.info("LangSmith Project: %s", os.getenv("LANGCHAIN_PROJECT"))


def run(query: str) -> FinalAgentOutput:
    """
    Runs the agent on the given query and returns structured output.
    """

    logger.info("Starting agent execution")
    logger.debug("User query: %s", query)

    agent_executor = build_agent()

    try:
        result = agent_executor.invoke({"input": query})

        logger.debug("Agent result keys: %s", result.keys())

        # -----------------------------
        # Extract final summary
        # -----------------------------
        raw_output = result.get("output", "")
        if isinstance(raw_output, list) and raw_output:
            summary_text = raw_output[0].get("text", "")
        else:
            summary_text = str(raw_output)

        logger.debug("Summary extracted")

        # -----------------------------
        # Initialize structured fields
        # -----------------------------
        key_trends = []
        business_impact = ""
        recommended_actions = []

        # -----------------------------
        # Extract tool outputs
        # -----------------------------
        steps = result.get("intermediate_steps", [])
        logger.debug("Number of intermediate steps: %d", len(steps))

        for action, observation in steps:
            tool_name = getattr(action, "tool", None) or getattr(action, "tool_name", None)
            logger.debug("Processing tool output: %s", tool_name)

            if tool_name == "analyze_trends":
                key_trends = observation.get("key_trends", [])
                logger.debug("Key trends extracted: %s", key_trends)

            elif tool_name == "make_decision":
                business_impact = observation.get("business_impact", "")
                recommended_actions = observation.get("recommended_actions", [])
                logger.debug("Business impact extracted")
                logger.debug("Recommended actions: %s", recommended_actions)

        logger.info("Agent execution completed successfully")

        return FinalAgentOutput(
            summary=summary_text,
            key_trends=key_trends,
            business_impact=business_impact,
            recommended_actions=recommended_actions,
        )

    except Exception as e:
        logger.exception("Agent execution failed")
        raise RuntimeError(f"Agent Execution failed: {str(e)}")


if __name__ == "__main__":
    print("\n🤖 AI Research & Decision Analysis Assistant\n")

    user_query = input("Enter your research question:  ")

    output = run(user_query)

    print("\n📊 Final Output\n")
    print(json.dumps(output.model_dump(), indent=2))



    # Impact of AI Agents on SaaS pricing