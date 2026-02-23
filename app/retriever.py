from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Qdrant

COLLECTION_NAME = "documind_sop"


def get_vectorstore():
    embeddings = HuggingFaceEmbeddings(
        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )

    vectorstore = Qdrant.from_existing_collection(
        embedding=embeddings,
        path="qdrant_storage",
        collection_name=COLLECTION_NAME,
    )

    return vectorstore
