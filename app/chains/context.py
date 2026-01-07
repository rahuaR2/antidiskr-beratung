from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from .schema import ContextResult
from .router import get_llm

def build_context_chain():
    llm = get_llm()
    parser = JsonOutputParser(pydantic_object=ContextResult)

    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "Du klassifizierst den Kontext einer geschilderten Diskriminierungserfahrung. "
         "Wähle 1-3 passende Kontexte aus der Liste: "
         "arbeitsplatz, oeffentlicher_raum, amt_behoerde, schule_hochschule, polizei_justiz, gesundheit_pflege, dienstleistung_markt, unklar. "
         "Gib nur JSON im Schema zurück."),
        ("human", "{text}\n\n{format_instructions}")
    ])

    return prompt | llm | parser
