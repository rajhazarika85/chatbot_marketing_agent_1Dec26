from pathlib import Path
import yaml

# Locate the semantic folder containing the YAML files
SEMANTIC_DIR = Path(__file__).resolve().parent


# Read a YAML file and convert it into a Python dictionary
def load_yaml(filename):
    with open(SEMANTIC_DIR / filename, "r", encoding="utf-8") as file:
        return yaml.safe_load(file)


# Combine schema, metrics and business rules into one dictionary
def load_semantic_context():
    context = {
        "schema": load_yaml("schema.yaml"),
        "metrics": load_yaml("metrics.yaml"),
        "business_rules": load_yaml("business_rules.yaml")
    }

    # Convert the dictionary into readable YAML text for the LLM
    return yaml.safe_dump(context, sort_keys=False)


# Test the semantic loader independently
if __name__ == "__main__":
    print(load_semantic_context())