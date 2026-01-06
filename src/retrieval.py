def retrieve_documents(vectorstore, query: str, k: int = 3):
    """
    Retrieve top-k relevant documents from the vector store.
    """
    results = vectorstore.similarity_search(query, k=k)
    return results
