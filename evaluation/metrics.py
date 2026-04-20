import json
from core.retriever import retrieve
from core.embeddings import get_embedding
from core.vectorstore import query_vectorstore
from core.config import TOP_K


def load_test_cases(path="evaluation/test_queries.json"):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


# -------------------------
# Precision@K
# -------------------------
def precision_at_k(retrieved_sources, expected_sources, k):
    retrieved_top_k = retrieved_sources[:k]
    relevant = 0

    for source in retrieved_top_k:
        if source in expected_sources:
            relevant += 1

    return relevant / k


# -------------------------
# Hit Rate (Did we retrieve at least one correct doc?)
# -------------------------
def hit_rate(retrieved_sources, expected_sources):
    for source in retrieved_sources:
        if source in expected_sources:
            return 1
    return 0


# -------------------------
# Full Evaluation Runner
# -------------------------
def evaluate():
    test_cases = load_test_cases()

    total_precision = 0
    total_hit_rate = 0

    for case in test_cases:
        question = case["question"]
        expected_sources = case["expected_sources"]

        # Get query embedding
        query_embedding = get_embedding(question)

        # Query vector store
        results = query_vectorstore(query_embedding, TOP_K)

        retrieved_metadata = results["metadatas"][0]
        retrieved_sources = [meta["source"] for meta in retrieved_metadata]

        p_at_k = precision_at_k(retrieved_sources, expected_sources, TOP_K)
        hit = hit_rate(retrieved_sources, expected_sources)

        total_precision += p_at_k
        total_hit_rate += hit

        print(f"\nQuestion: {question}")
        print(f"Retrieved: {retrieved_sources}")
        print(f"Expected: {expected_sources}")
        print(f"Precision@{TOP_K}: {p_at_k:.2f}")
        print(f"Hit Rate: {hit}")

    avg_precision = total_precision / len(test_cases)
    avg_hit_rate = total_hit_rate / len(test_cases)

    print("\n==============================")
    print("FINAL EVALUATION RESULTS")
    print("==============================")
    print(f"Average Precision@{TOP_K}: {avg_precision:.2f}")
    print(f"Average Hit Rate: {avg_hit_rate:.2f}")

    return {
        "avg_precision_at_k": avg_precision,
        "avg_hit_rate": avg_hit_rate
    }