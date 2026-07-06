from sentence_transformers import SentenceTransformer
import faiss
import numpy as np
from langchain_text_splitters import RecursiveCharacterTextSplitter

with open("businesses/restaurant/restaurant_info.txt", "r") as file:
    restaurant_data = file.read()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)

chunks = splitter.split_text(restaurant_data)

model = SentenceTransformer("all-MiniLM-L6-v2")

chunk_embeddings = model.encode(chunks)

dimension = chunk_embeddings.shape[1]
index = faiss.IndexFlatL2(dimension)
index.add(np.array(chunk_embeddings))

question = "What time do you close on Saturday?"
question_embedding = model.encode([question])

distances, results = index.search(np.array(question_embedding), k=1)

print("Question:", question)
print("\nBest matching chunk:")
print(chunks[results[0][0]])
