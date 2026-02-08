def route_query(query: str, sections: list):
    """
    Route user query to relevant document sections.
    """
    query_lower = query.lower()

    summary_keywords = ["summarize", "summary", "explain", "overview"]
    lookup_keywords = ["what is", "how many", "total", "accuracy", "f1", "amount"]

    # 1. Summary queries
    if any(word in query_lower for word in summary_keywords):
        for section in sections:
            if section["section"].lower() in query_lower:
                return [section]
        return sections[:1]

    # 2. Direct lookup queries
    if any(word in query_lower for word in lookup_keywords):
        return sections

    # 3. Section-specific queries
    for section in sections:
        if section["section"].lower() in query_lower:
            return [section]

    # 4. Fallback: return first few sections
    return sections[:2]
