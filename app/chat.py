from langchain_community.llms import HuggingFacePipeline
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from transformers import pipeline
from langchain_community.vectorstores import Qdrant



def get_qa_chain():
    # Load vectorstore
    vectorstore = Qdrant(
    collection_name="doc_collection",
    embeddings=embeddings,
    location=":memory:",
)

    # Strict retriever (limit context)
    retriever = vectorstore.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 5}
    )

    # Load local LLM (FLAN-T5)
    hf_pipeline = pipeline(
        "text2text-generation",
        model="google/flan-t5-base",
        max_length=512,
         
    )

    llm = HuggingFacePipeline(pipeline=hf_pipeline)

    # Strong grounding prompt
    template = """
You are a document assistant.

Use ONLY the information provided in the context below to answer the question.

If the answer is not found in the context, say:
"The document does not contain this information."

Do NOT make up answers.

Context:
{context}

Question:
{question}

Answer:
"""

    prompt = PromptTemplate(
        template=template,
        input_variables=["context", "question"],
    )

    # Build RetrievalQA chain
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": prompt},
        return_source_documents=True,
    )
    

    return qa_chain
