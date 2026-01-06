from langchain_openai import ChatOpenAI

def get_llm(model: str = "gpt-4o-mini", temperature: float = 0):
    return ChatOpenAI(model=model, temperature=temperature)

def generate_answer(llm, query: str, docs):
    context = "\n\n".join([doc.page_content for doc in docs])

    prompt = f"""
You are an assistant answering strictly from the context below.
If the answer is not in the context, say "Answer not found in provided documents."

Context:
{context}

Question:
{query}

Answer:
"""
    response = llm.invoke(prompt)
    return response.content
