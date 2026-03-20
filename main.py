import os
import matplotlib.pyplot as plt

from src.ingestion import ingest_sources
from src.extraction import extract_claims
from src.grouping import flatten_claims, group_similar_claims, format_groups
from src.digest import save_digest_md, save_sources_json


def load_urls(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return [line.strip() for line in f if line.strip()]
    except Exception as e:
        print(f"[ERROR] Could not read URL file: {e}")
        return []


if __name__ == "__main__":
    print(" Loading URLs...")
    urls = load_urls("data/sample_urls.txt")

    if not urls:
        print(" No URLs found. Exiting.")
        exit()

    print(" Ingesting sources...")
    documents = ingest_sources(urls=urls)

    if not documents:
        print(" No documents fetched. Exiting.")
        exit()

    print(f" Loaded {len(documents)} documents")

    print(" Extracting claims...")
    claims_dict = extract_claims(documents)

    if not claims_dict:
        print(" No claims extracted. Exiting.")
        exit()

    print(" Flattening claims...")
    all_claims = flatten_claims(claims_dict)

    print(f" Total claims: {len(all_claims)}")

    print(" Grouping similar claims...")
    
    # Configurable threshold
    groups = group_similar_claims(all_claims, threshold=0.7)

    formatted_groups = format_groups(groups)

    if not formatted_groups:
        print(" No groups formed. Exiting.")
        exit()

    print(f" Total themes: {len(formatted_groups)}")

    #  Warn before overwrite
    if os.path.exists("output/digest.md"):
        print(" Output already exists. Overwriting...")

    print(" Saving outputs...")
    save_digest_md(formatted_groups)
    save_sources_json(claims_dict)

    print(" Generating visualization...")

    #  Visualization: Claims per theme
    sizes = [len(g["claims"]) for g in formatted_groups]

    plt.figure()
    plt.bar(range(len(sizes)), sizes)
    plt.title("Claims per Theme")
    plt.xlabel("Theme Index")
    plt.ylabel("Number of Claims")
    plt.show()

    print(" DONE! Check the 'output/' folder for results.")