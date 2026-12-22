from knowledge_base.vector_store import create_vector_store

vector_store = create_vector_store()


def retrieve_information(customer_query):

    if not customer_query or not customer_query.strip():
        return ""

    results = vector_store.similarity_search_with_relevance_scores(
        customer_query,
        k=4
    )

    retrieved_context = []
    seen = set()

    relevance_threshold = 0.35

    for document, score in results:

        if score < relevance_threshold:
            continue

        content = document.page_content.strip()

        normalized_content = " ".join(content.lower().split())

        if content and normalized_content not in seen:

            retrieved_context.append(content)
            seen.add(normalized_content)

    if not retrieved_context:
        return ""

    return "\n\n".join(retrieved_context)