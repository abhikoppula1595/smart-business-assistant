from models.llm import generate_answer
from rag.vector_store import create_faiss_index, search_index
from rag.embeddings import create_embeddings
from rag.splitter import split_text_into_chunks
from rag.loader import load_all_documents
from fastapi import FastAPI


from langchain_text_splitters import RecursiveCharacterTextSplitter

app = FastAPI()

restaurant_data = load_all_documents("businesses/restaurant")

chunks = split_text_into_chunks(restaurant_data)

chunk_embeddings = create_embeddings(chunks)

index = create_faiss_index(chunk_embeddings)


@app.get("/")
def home():
    return {"message": "Smart Business Assistant RAG API is running"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}


@app.get("/ask")
def ask(question: str):
    question_embedding = create_embeddings([question])
    results = search_index(index, question_embedding, k=2)

    matched_chunks = [chunks[i] for i in results[0]]
    context = "\n\n".join(matched_chunks)

    prompt = f"""
You are a helpful restaurant assistant.
Answer the user's question using only the restaurant information below. Provide a clear, friendly, one-sentence answer.
If the answer is not clearly present, say: "I don't have that information."
Do not guess or add extra details.

Restaurant Information:
{context}

User Question:
{question}
"""

    answer = generate_answer(prompt)

    return {
        "matched_chunk": matched_chunks,
        "answer": answer
}
