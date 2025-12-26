def generate_explanation(query: str, distance: float, click_boost: int):
    """
    Generate an explainable reason based on semantic similarity
    and user behavior signals.
    """

    # FAISS distance → relevance bucket
    if distance < 0.6:
        relevance = "highly relevant to"
    elif distance < 1.2:
        relevance = "moderately related to"
    else:
        relevance = "loosely related to"

    explanation = (
        f"This product is {relevance} your query '{query}' "
        f"based on semantic similarity."
    )

    if click_boost > 0:
        explanation += (
            f" It is ranked higher due to {click_boost} prior user interactions."
        )

    return explanation
