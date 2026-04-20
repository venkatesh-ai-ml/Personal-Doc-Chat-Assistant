import os
from PyPDF2 import PdfReader
from docx import Document

def load_documents(folder_path="data/raw"):
    documents = []

    for filename in os.listdir(folder_path):
        file_path = os.path.join(folder_path, filename)

        if filename.endswith(".pdf"):
            reader = PdfReader(file_path)
            text = "\n".join([page.extract_text() or "" for page in reader.pages])
            documents.append({"content": text, "source": filename})

        elif filename.endswith(".docx"):
            doc = Document(file_path)
            text = "\n".join([para.text for para in doc.paragraphs])
            documents.append({"content": text, "source": filename})

    return documents