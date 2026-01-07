from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser
from app.chains.router import get_llm
from app.chains.schema import ContextInfo, ContextDomain


def build_context_chain():
    llm = get_llm()
    parser = PydanticOutputParser(pydantic_object=ContextInfo)

    prompt = ChatPromptTemplate.from_messages([
        (
            "system",
            "Du analysierst eine geschilderte Diskriminierungserfahrung und ordnest sie einem Kontext zu.\n\n"
            "Erkenne genau EINEN primären Kontext aus:\n"
            "- bildung (Schule, Hochschule, Lehrer, Unterricht)\n"
            "- arbeitsmarkt (Bewerbung, Kolleg:innen, Vorgesetzte, Arbeitsplatz)\n"
            "- gesundheitswesen (Krankenhaus, Arzt, Pflege)\n"
            "- polizei_justiz (Polizei, Gericht, Kontrolle)\n"
            "- wohnungsmarkt (Wohnungssuche, Vermieter)\n"
            "- oeffentlicher_raum (Straße, Bahn, Alltag)\n"
            "- digitale_raeume (Social Media, Online-Kommentare)\n"
            "- behoerden_verwaltung (Amt, Behörde, Jobcenter)\n"
            "- unklar\n\n"
            "Nutze Textsignale (z. B. 'Lehrer', 'Amt', 'Kollegen') als Begründung.\n"
            "Antworte ausschließlich im vorgegebenen JSON-Format."
        ),
        ("human", "{text}\n\n{format_instructions}")
    ])

    return prompt | llm | parser
