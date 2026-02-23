import os
import shutil
from langchain_community.document_loaders import PyPDFLoader
from langchain.schema import Document
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Qdrant

from app.config import (
    COLLECTION_NAME,
    QDRANT_PATH,
    EMBEDDING_MODEL_NAME,
)

PDF_FOLDER = "data/pdfs"

# Known resume sections
SECTION_NAMES = [
    "education",
    "projects",
    "technical skills",
    "skills",
    "experience",
    "work experience",
    "internship",
    "certifications",
    "achievements",
    "profile",
    "summary"
]


def extract_sections(pages, file_name):
    documents = []

    current_section = None
    section_content = ""
    section_start_page = None

    for page in pages:
        page_number = page.metadata.get("page", 0) + 1
        lines = page.page_content.split("\n")

        for line in lines:
            clean_line = line.strip()
            lower_line = clean_line.lower()

            if lower_line in SECTION_NAMES:
                if current_section:
                    documents.append(
                        Document(
                            page_content=section_content.strip(),
                            metadata={
                                "section": current_section,
                                "source_document": file_name,
                                "page_number": section_start_page
                            }
                        )
                    )

                current_section = lower_line
                section_content = ""
                section_start_page = page_number

            else:
                section_content += clean_line + "\n"

    if current_section:
        documents.append(
            Document(
                page_content=section_content.strip(),
                metadata={
                    "section": current_section,
                    "source_document": file_name,
                    "page_number": section_start_page
                }
            )
        )

    return documents


def ingest_documents():
    print("Starting ingestion pipeline...")

    if not os.path.exists(PDF_FOLDER):
        print(f"PDF folder not found: {PDF_FOLDER}")
        return

    all_documents = []

    for file in os.listdir(PDF_FOLDER):
        if file.endswith(".pdf"):
            file_path = os.path.join(PDF_FOLDER, file)

            loader = PyPDFLoader(file_path)
            pages = loader.load()

            if not pages:
                print(f"No pages found in {file}")
                continue

            docs = extract_sections(pages, file)

            all_documents.extend(docs)

    print(f"Total sections stored: {len(all_documents)}")

    if not all_documents:
        print("No sections detected. Check section names.")
        return

    # Delete old Qdrant storage
    if os.path.exists(QDRANT_PATH):
        shutil.rmtree(QDRANT_PATH)
        print("Old Qdrant storage deleted.")

    # Create embedding model
    embedding_model = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL_NAME
    )

    # Create new collection and insert documents
    Qdrant.from_documents(
        all_documents,
        embedding_model,
        path=QDRANT_PATH,
        collection_name=COLLECTION_NAME,
    )

    print("Ingestion completed successfully.")


if __name__ == "__main__":
    ingest_documents()
