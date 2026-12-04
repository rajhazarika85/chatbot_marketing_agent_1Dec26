from pathlib import Path

root = Path("marketing_analytics_agent")

structure = {
    "app": [
        "main.py",
        "ui.py"
    ],
    "workflows": [
        "graph.py",
        "state.py",
        "nodes.py"
    ],
    "tools": [
        "sql_executor.py",
        "sql_validator.py"
    ],
    "connectors": [
        "base.py",
        "duckdb_connector.py"
    ],
    "llm": [
        "ollama_provider.py"
    ],
    "semantic": [
        "schema.yaml",
        "metrics.yaml",
        "business_rules.yaml"
    ],
    "prompts": [
        "sql_generation.txt",
        "analysis.txt"
    ],
    "data": [
        "campaigns.csv",
        "engagements.csv",
        "adoptions.csv"
    ],
    "config": [
        "settings.yaml"
    ],
    "tests": [
        "test_sql_validator.py",
        "test_workflow.py"
    ]
}

# Create root directory
root.mkdir(parents=True, exist_ok=True)

# Create folders and files
for folder, files in structure.items():
    folder_path = root / folder
    folder_path.mkdir(parents=True, exist_ok=True)

    for file in files:
        file_path = folder_path / file
        file_path.touch(exist_ok=True)

# Create root-level files
root_files = [
    ".env",
    ".gitignore",
    "requirements.txt",
    "README.md"
]

for file in root_files:
    (root / file).touch(exist_ok=True)

print("Project structure created successfully!")
print(f"Project location: {root.resolve()}")