import os
from pathlib import Path
from dotenv import load_dotenv
from langchain_groq import ChatGroq

# Locate the project root directory
ROOT_DIR = Path(__file__).resolve().parents[1]

# Load API credentials and model configuration
load_dotenv(ROOT_DIR / ".env")


# Initialize and return the Qwen language model
def get_llm():

    # Ensure the API key is available
    if not os.getenv("GROQ_API_KEY"):
        raise ValueError("GROQ_API_KEY is missing")

    # Create the LLM using the configured model
    llm = ChatGroq(
        model=os.getenv("GROQ_MODEL", "qwen/qwen3.8-27b"),
        temperature=0,
        reasoning_format="hidden",
        max_retries=2
    )

    return llm


# Test the LLM connection independently
if __name__ == "__main__":
    llm = get_llm()

    # Send a simple question to verify connectivity
    response = llm.invoke("What is marketing analytics? Answer in one sentence.")

    # Display the generated response
    print(response.content)