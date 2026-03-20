import json
import os


def generate_digest_md(groups):
    """
    Generate markdown content from grouped claims
    """
    content = "# Research Digest\n\n"

    for i, group in enumerate(groups):
        content += f"## Theme {i+1}\n"
        content += f"{group['theme']}\n\n"

        content += "### Claims:\n"
        for claim in group["claims"]:
            content += f"- {claim}\n"

        content += "\n### Sources:\n"
        for source in group["sources"]:
            content += f"- {source}\n"

        content += "\n---\n\n"

    return content


def save_digest_md(groups, output_path="output/digest.md"):
    """
    Save markdown digest file
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    content = generate_digest_md(groups)

    with open(output_path, "w", encoding="utf-8") as f:
        f.write(content)


def save_sources_json(claims_dict, output_path="output/sources.json"):
    """
    Save claims per source as JSON
    """
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as f:
        json.dump(claims_dict, f, indent=2)


#  Test Run
if __name__ == "__main__":
    # Dummy test data
    groups = [
        {
            "theme": "AI is a field of computer science",
            "claims": [
                "Artificial intelligence is a field of computer science.",
                "AI enables machines to perform tasks requiring intelligence."
            ],
            "sources": ["source1", "source2"]
        }
    ]

    claims_dict = {
        "source1": [{"claim": "AI is a field", "evidence": "AI is a field"}]
    }

    save_digest_md(groups)
    save_sources_json(claims_dict)

    print(" Digest and JSON saved in output/")