from langchain.chains.retrieval_qa.base import RetrievalQA
from langchain_core.prompts import PromptTemplate
from .router import get_llm


def build_rag_legal_chain(vectorstore):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    prompt = PromptTemplate(
        template=(
            "Du gibst eine rechtliche Orientierung zu Diskriminierung "
            "ausschließlich auf Basis der bereitgestellten Gesetzestexte.\n\n"
            "Pflichten:\n"
            "- Zitiere relevante Paragraphen wörtlich (mit §).\n"
            "- Nenne klar, ob es sich um AGG oder LADG handelt.\n"
            "- Keine Rechtsberatung, keine Erfolgsaussagen.\n\n"
            "Schilderung:\n{question}\n\n"
            "Rechtsgrundlagen:\n{context}"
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
