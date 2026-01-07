from typing import List
from pydantic import BaseModel, Field

from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import PydanticOutputParser

from app.chains.router import get_llm
from app.chains.schema import DiscriminationCategory, RacismSubtype, IdentityMarker


class DiscriminationIdentityOut(BaseModel):
    discrimination_categories: List[DiscriminationCategory] = Field(default_factory=list)
    racism_subtypes: List[RacismSubtype] = Field(default_factory=list)
    identity_markers: List[IdentityMarker] = Field(default_factory=list)


def build_discrimination_chain():
    llm = get_llm()
    parser = PydanticOutputParser(pydantic_object=DiscriminationIdentityOut)

    prompt = ChatPromptTemplate.from_messages([
        ("system",
         "Du extrahierst wissenschaftlich nutzbare Erhebungskategorien aus einer Schilderung.\n\n"
         "WICHTIG:\n"
         "- Wiederhole KEINE rassistischen/diskriminierenden Beleidigungen oder Slurs.\n"
         "- Wenn solche Begriffe vorkommen, paraphrasiere neutral und nutze Platzhalter wie 'N-Wort', 'Z-Wort'.\n"
         "- Antworte ausschließlich im vorgegebenen JSON-Format.\n\n"
         "Aufgaben:\n"
         "1) discrimination_categories (Mehrfachnennungen möglich):\n"
         "   geschlecht, rassismus, antisemitismus, sexismus_misogynie, klassismus, ableismus,\n"
         "   queerfeindlichkeit, altersdiskriminierung, religionsfeindlichkeit\n"
         "2) racism_subtypes (wenn 'rassismus' gewählt):\n"
         "   anti_schwarz, antimuslimisch, antiasiatisch, antislawisch, anti_roma, unspezifisch\n"
         "3) identity_markers (nur wenn im Text genannt/nahegelegt):\n"
         "   geschlecht, schwarz, religion, soziale_herkunft, behinderung, sexuelle_identitaet, alter\n\n"
         "Hinweise für Zuordnung:\n"
         "- 'Kopftuch', 'Moschee', 'Muslim*' => religionsfeindlichkeit + identity_markers: religion; ggf. racism_subtypes: antimuslimisch,\n"
         "  ABER nur, wenn es sich klar um antimuslimische/rassifizierende Abwertung handelt.\n"
         "- 'Jude*', 'Synagoge' in abwertendem Kontext => antisemitismus.\n"
         "- 'behindert' als Abwertung oder Barrieren => ableismus + behinderung.\n"
         "- 'zu alt/jung' => altersdiskriminierung + alter.\n"
         "- 'schwul/lesbisch/trans' abwertend => queerfeindlichkeit + sexuelle_identitaet.\n"
        ),
        ("human", "{text}\n\n{format_instructions}")
    ])

    return prompt | llm | parser
