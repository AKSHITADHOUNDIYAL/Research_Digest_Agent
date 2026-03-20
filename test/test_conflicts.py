from src.grouping import flatten_claims, group_similar_claims

def test_conflicting_claims_not_merged():
    claims = [
        {"claim": "AI increases jobs", "source": "A"},
        {"claim": "AI decreases jobs", "source": "B"}
    ]

    groups = group_similar_claims(claims, threshold=0.9)

    assert len(groups) == 2