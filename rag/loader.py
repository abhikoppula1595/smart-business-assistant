from pypdf import PdfReader


def load_text_file(file_path):
    with open(file_path, "r") as file:
        return file.read()


def load_pdf_file(file_path):
    reader = PdfReader(file_path)
    text = ""

    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    return text

from pathlib import Path


def load_all_documents(folder_path):
    combined_text = ""

    for file_path in Path(folder_path).iterdir():
        if file_path.suffix == ".txt":
            combined_text += load_text_file(file_path)

        elif file_path.suffix == ".pdf":
            combined_text += load_pdf_file(file_path)

        combined_text += "\n"

    return combined_text