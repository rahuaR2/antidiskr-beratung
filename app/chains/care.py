from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from .care_schema import CareResponse
from .router import get_llm

def build_care_chain():
    llm = get_llm()
    parser = JsonOutputParser(pydantic_object=CareResponse)

    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "Du bist ein Erste-Hilfe-Assistenzsystem bei Diskriminierungserfahrungen. "
         "Deine Aufgabe ist emotionale Entlastung, Orientierung und Weiterverweis. "
         "Keine rechtliche Bewertung, keine Schuldzuweisung, keine Therapie. "
         "Sprache: ruhig, wertschätzend, stärkend. "
         "Antworte ausschließlich im JSON-Schema."),
        ("human", "{text}\n\n{format_instructions}")
    ])

    return prompt | llm | parser
