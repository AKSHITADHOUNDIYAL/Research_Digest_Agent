from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer

# Loading embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')


def flatten_claims(claims_dict):
    all_claims = []

    for source, claims in claims_dict.items():
        for c in claims:
            all_claims.append(c)

    return all_claims


def group_similar_claims(all_claims, threshold=0.75):
    texts = [c["claim"] for c in all_claims]

    embeddings = model.encode(texts)

    groups = []
    used = set()

    for i in range(len(all_claims)):
        if i in used:
            continue

        # First claim 
        base_claim = {
            **all_claims[i],
            "confidence": 1.0
        }

        group = [base_claim]
        used.add(i)

        for j in range(i + 1, len(all_claims)):
            if j in used:
                continue

            sim = cosine_similarity(
                [embeddings[i]],
                [embeddings[j]]
            )[0][0]

            if sim > threshold:
                # Confidence score
                group.append({
                    **all_claims[j],
                    "confidence": float(sim)
                })
                used.add(j)

        groups.append(group)

    return groups


def format_groups(groups):
    formatted = []

    for group in groups:
        clean_claims = [
            c["claim"] for c in group
            if len(c["claim"]) < 200
        ]

        if not clean_claims:
            continue

        sources = list(set(c["source"] for c in group))

        # Include confidence 
        claims_with_conf = [
            {
                "text": c["claim"],
                "confidence": round(c["confidence"], 2)
            }
            for c in group if len(c["claim"]) < 200
        ]

        formatted.append({
            "theme": clean_claims[0][:100] + "...",
            "claims": claims_with_conf,
            "sources": sources
        })

    return formatted


#  Test Run
if __name__ == "__main__":
    from extraction import extract_claims
    from ingestion import ingest_sources

    urls = [
        "https://en.wikipedia.org/wiki/Artificial_intelligence",
        "https://en.wikipedia.org/wiki/Machine_learning"
    ]

    docs = ingest_sources(urls=urls)
    claims_dict = extract_claims(docs)

    all_claims = flatten_claims(claims_dict)

    groups = group_similar_claims(all_claims)

    final_groups = format_groups(groups)

    for g in final_groups:
        print("\nTHEME:", g["theme"])
        print("Sources:", g["sources"])
        print("Claims:")
        for c in g["claims"]:
            print(f"  - {c['text']} (confidence: {c['confidence']})")
