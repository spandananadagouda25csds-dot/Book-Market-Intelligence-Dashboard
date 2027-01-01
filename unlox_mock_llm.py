
def call_llm(review):
    """
    Local mock sentiment function.
    Returns a sentiment label based on review context.
    """

    text = review.lower()

    positive_words = [
        "love", "great", "excellent", "good",
        "mast", "amazing", "disappoint"
    ]

    negative_words = [
        "stale", "damaged", "leaked", "late",
        "refund", "poor", "broken"
    ]

    if "does not disappoint" in text:
        return "positive"

    if "leaked all over" in text:
        return "negative"

    positive = sum(word in text for word in positive_words)
    negative = sum(word in text for word in negative_words)

    if positive > negative:
        return "positive"
    elif negative > positive:
        return "negative"
    else:
        return "neutral"
