from src.ingestion import load_documents
from src.chunking import create_chunks
from src.embeddings import get_embedding_model
from src.vectorstore import create_vectorstore
from src.retrieval import retrieve_documents
from src.generation import get_llm, generate_answer
from dotenv import load_dotenv
import os

load_dotenv()

# 1.Load documents 
# -----------------------------
DATA_DIR = "data"
documents = load_documents(DATA_DIR)
print(f"✅ Loaded documents: {len(documents)}")

# -----------------------------
# 2. Chunk documents
# -----------------------------
chunks = create_chunks(documents)
print(f"✅ Created chunks: {len(chunks)}")

# -----------------------------
# 3. Create embeddings
# -----------------------------
embedding_model = get_embedding_model()

# -----------------------------
# 4. Create FAISS vector store
# -----------------------------
vectorstore = create_vectorstore(chunks, embedding_model)
print("✅ FAISS index created")

# -----------------------------
# 5. Retrieval
    
# -----------------------------
# 6. Generation (RAG Answer)
# -----------------------------
llm=get_llm()




queries = [
    "How many parts are there in the CSIR NET exam?",
    "What is the age limit for JRF?",
    "What stipend is given during the first two years?"
]

for query in queries:
    print("\n" + "=" * 80)
    print("🔍 Question:", query)

    retrieved_docs = retrieve_documents(vectorstore, query)
    answer = generate_answer(llm, query, retrieved_docs)

    print("\n🧠 Answer:")
    print(answer)

    print("\n📚 Sources:")
    for doc in retrieved_docs:
        print("-", doc.metadata["source"])

