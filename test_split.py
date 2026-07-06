from langchain_text_splitters import RecursiveCharacterTextSplitter

with open("businesses/restaurant/restaurant_info.txt", "r") as file:
    restaurant_data = file.read()

splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=20
)

chunks = splitter.split_text(restaurant_data)

for i, chunk in enumerate(chunks):
    print(f"\n--- Chunk {i + 1} ---")
    print(chunk)
