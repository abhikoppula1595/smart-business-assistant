from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_text_into_chunks(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=100,
        chunk_overlap=20
    )

    return splitter.split_text(text)
