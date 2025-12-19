import os
from dotenv import load_dotenv

load_dotenv()

REQUIRED_ENV_VARS = [
    "OPENAI_API_KEY",
    "LANGCHAIN_API_KEY",
    "LANGCHAIN_PROJECT",
]


missing_vars = [var for var in REQUIRED_ENV_VARS if not os.getenv(var)]

if missing_vars:
    raise EnvironmentError(
        f"Missing required environment varables : {','.join(missing_vars)}"
    )

TAVILY_API_KEY  = os.getenv("TAVILY_API_KEY")

print("All KEYS LOADED")