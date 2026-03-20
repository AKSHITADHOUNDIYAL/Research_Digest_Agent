import re

def split_into_sentences(text):
    return re.split(r'(?<=[.!?])\s+', text)


def clean_sentence(sentence):
    # Remove citations like [1], [a]
    sentence = re.sub(r'\[[^\]]*\]', '', sentence)
    return sentence.strip()


def is_valid_sentence(sentence):
    sentence = sentence.strip()

    # Relax length
    if len(sentence) < 40:
        return False

    blacklist = [
        "click", "login", "sign up", "subscribe",
        "navigation", "menu", "sidebar",
        "disambiguation", "random article",
        "contact us", "main page", "contents",
        "languages", "edit", "help"
    ]

    for word in blacklist:
        if word in sentence.lower():
            return False

    return True

def extract_claims_from_doc(doc):
    text = doc["text"]

    sentences = split_into_sentences(text[:8000])

    claims = []

    for sentence in sentences:
        sentence = clean_sentence(sentence)

        if is_valid_sentence(sentence):
            claims.append({
                "claim": sentence,
                "evidence": sentence,
                "source": doc["source"]
            })

    return claims[:5]  # limit per document


def extract_claims(documents):
    all_claims = {}

    for doc in documents:
        claims = extract_claims_from_doc(doc)

        if claims:
            all_claims[doc["source"]] = claims

    return all_claims


#  Test Run
if __name__ == "__main__":
    from ingestion import ingest_sources

    test_urls = [
        "https://en.wikipedia.org/wiki/Artificial_intelligence",
        "https://en.wikipedia.org/wiki/Machine_learning"
    ]

    docs = ingest_sources(urls=test_urls)

    claims = extract_claims(docs)

    for source, clist in claims.items():
        print(f"\nSOURCE: {source}")
        for c in clist:
            print("-", c["claim"])
