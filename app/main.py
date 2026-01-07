from dotenv import load_dotenv

from app.chains.context_chain import build_context_chain
from app.chains.care import build_care_chain
from app.chains.discrimination_chain import build_discrimination_chain
from app.chains.intersectionality_logic import build_intersectionality

from app.chains.rag_setup import build_or_load_vectorstore
from app.chains.legal_chain import build_legal_chain

from app.output_builder import build_case_output
from app.analytics.mapper import case_output_to_analytics
from app.analytics.export import append_analytics_to_csv


load_dotenv()


def run(text: str):
    context_chain = build_context_chain()
    care_chain = build_care_chain()
    discrimination_chain = build_discrimination_chain()

    context = context_chain.invoke({
        "text": text,
        "format_instructions": context_chain.steps[-1].get_format_instructions()
    })

    discrimination = discrimination_chain.invoke({
        "text": text,
        "format_instructions": discrimination_chain.steps[-1].get_format_instructions()
    })

    intersectionality = build_intersectionality(
        discrimination.identity_markers
    )

    vectorstore = build_or_load_vectorstore()
    legal_chain = build_legal_chain(vectorstore)

    legal_query = f"""
Erfahrung:
{text}

Kontext:
{context.primary_domain}

Diskriminierungskategorien:
{discrimination.discrimination_categories}

Identitätsmerkmale:
{discrimination.identity_markers}
"""

    legal_result = legal_chain.invoke({"query": legal_query})

    care = care_chain.invoke({
        "text": text,
        "format_instructions": care_chain.steps[-1].get_format_instructions()
    })

    case_output = build_case_output(
        context=context,
        discrimination=discrimination,
        intersectionality=intersectionality,
        legal_result=legal_result,
        care_text=care,
    )

    analytics_record = case_output_to_analytics(case_output)

    append_analytics_to_csv([analytics_record])

    return case_output, analytics_record




if __name__ == "__main__":
    print("\nAntidiskriminierungs-Berater (CLI)")
    print("--------------------------------\n")

    text = input("Schilderung eingeben:\n> ").strip()

    case_output, analytics_record = run(text)

    print("\n--- Finaler strukturierter Output (CaseOutput) ---")
    print(case_output.model_dump_json(indent=2, ensure_ascii=False))

    print("\n--- Analytics Record (anonymisiert) ---")
    print(analytics_record.model_dump())
