from langchain.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate
from .router import get_llm

def build_rag_legal_chain(vectorstore):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 4})

    prompt = PromptTemplate(
        template=(
            "Du gibst eine rechtliche Orientierung auf Basis des AGG und LADG.\n"
            "Zitiere relevante Paragraphen wörtlich.\n"
            "Keine Rechtsberatung, keine Erfolgseinschätzung.\n\n"
            "Frage:\n{question}\n\n"
            "Kontext:\n{context}"
        ),
        input_variables=["question", "context"]
    )

    return RetrievalQA.from_chain_type(
        llm=get_llm(),
        retriever=retriever,
        chain_type="stuff",
        chain_type_kwargs={"prompt": prompt},
        return_source_documents=True
    )
