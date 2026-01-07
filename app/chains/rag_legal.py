from .schema import LegalOrientation

def simple_legal_orientation(contexts: list[str], agg_merkmale: list[str]) -> LegalOrientation:
    likely = []
    # Heuristik für MVP:
    if "amt_behoerde" in contexts or "polizei_justiz" in contexts:
        likely.append("LADG")
    if "arbeitsplatz" in contexts or "dienstleistung_markt" in contexts:
        likely.append("AGG")
    if not likely:
        likely = ["AGG"]  # default Orientierung

    notes = "Orientierende Einordnung. Für verbindliche Prüfung: Beratungsstelle/Jurist:in."
    return LegalOrientation(likely_applicable=likely, notes=notes, citations=[])
