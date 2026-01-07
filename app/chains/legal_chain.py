from langchain.chains import RetrievalQA
from langchain_core.prompts import PromptTemplate
from app.chains.router import get_llm


def build_legal_chain(vectorstore):
    retriever = vectorstore.as_retriever(search_kwargs={"k": 5})

    prompt = PromptTemplate(
        template=(
            "Du gibst eine rechtliche Orientierung zu Diskriminierung.\n"
            "Nutze ausschließlich die bereitgestellten Gesetzestexte (AGG, LADG).\n\n"
            "Regeln:\n"
            "- Zitiere relevante Paragraphen mit §.\n"
            "- Trenne AGG und LADG klar.\n"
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
