from langchain_community.vectorstores import Qdrant
from langchain_community.embeddings import HuggingFaceEmbeddings
from qdrant_client import QdrantClient
from app.config import COLLECTION_NAME, QDRANT_PATH, EMBEDDING_MODEL_NAME

embedding_model = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL_NAME)

client = QdrantClient(path=QDRANT_PATH)

vectorstore = Qdrant(
    client=client,
    collection_name=COLLECTION_NAME,
    embeddings=embedding_model,
)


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


def detect_section_from_question(question: str):
    question_lower = question.lower()

    for section in SECTION_NAMES:
        if section in question_lower:
            return section

    return None


def get_section_answer(question: str):

    section = detect_section_from_question(question)

    if not section:
        return None, []

    docs = vectorstore.similarity_search(
        query=section,
        k=1,
        filter={"section": section}
    )

    if not docs:
        return None, []

    return docs[0].page_content, docs
