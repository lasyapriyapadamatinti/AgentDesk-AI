from knowledge_base.vector_store import create_vector_store

vector_store = create_vector_store()


def retrieve_information(customer_query):

    results = vector_store.similarity_search(
        customer_query,
        k=2
    )

    retrieved_context = []
    seen = set()

    for result in results:

        content = result.page_content.strip()

        if content not in seen:
            retrieved_context.append(content)
            seen.add(content)

    return "\n\n".join(retrieved_context)