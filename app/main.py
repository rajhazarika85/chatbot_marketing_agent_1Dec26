# from connectors.duckdb_connector import get_connection


# def main():
#     conn = get_connection()
#     print(conn.execute("SHOW TABLES").fetchdf())
#     conn.close()


# if __name__ == "__main__":
#     main()

from pathlib import Path
from langchain_core.messages import SystemMessage, HumanMessage
from semantic.loader import load_semantic_context
from llm.groq_provider import get_llm

# Locate the project root directory
ROOT_DIR = Path(__file__).resolve().parents[1]


# Load the SQL generation prompt from the text file
def load_prompt():
    prompt_path = ROOT_DIR / "prompts" / "sql_generation.txt"

    return prompt_path.read_text(encoding="utf-8")


# Convert a natural-language question into SQL
def generate_sql(question):

    # Load schema, metrics and business rules
    semantic_context = load_semantic_context()

    # Load the SQL generation instructions
    prompt_template = load_prompt()

    # Insert semantic context into the prompt
    system_prompt = prompt_template.format(
        semantic_context=semantic_context
    )

    # Initialize the Qwen LLM
    llm = get_llm()

    # Separate system instructions from the user question
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=question)
    ]

    # Send the messages to Qwen
    response = llm.invoke(messages)

    # Return the generated SQL as text
    return response.content.strip()


# Entry point of the application
def main():

    # Accept a marketing business question from the user
    question = input("Ask a marketing question: ")

    # Generate SQL using the semantic context and LLM
    sql = generate_sql(question)

    # Display the generated SQL without executing it
    print("\nGenerated SQL:\n")
    print(sql)


# Execute main only when this module is run directly
if __name__ == "__main__":
    main()