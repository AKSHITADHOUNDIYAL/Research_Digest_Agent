from src.grouping import flatten_claims, group_similar_claims


def test_flatten_claims():
    claims_dict = {
        "A": [{"claim": "AI is useful", "source": "A"}],
        "B": [{"claim": "ML is a subset of AI", "source": "B"}]
    }

    flat = flatten_claims(claims_dict)
    assert len(flat) == 2


def test_grouping_basic():
    claims = [
        {"claim": "AI is useful", "source": "A"},
        {"claim": "Artificial intelligence is useful", "source": "B"}
    ]

    groups = group_similar_claims(claims, threshold=0.5)
    assert len(groups) >= 1
