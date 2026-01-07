# Antidiskriminierungs-Beratung (RAG + LangChain)

Empathische Erstkontakt-Beratung für Diskriminierungserfahrungen:
- Kontext- & Diskriminierungsanalyse (inkl. Intersektionalität)
- Erste Hilfe / Stabilisierung
- Rechtliche Orientierung per RAG (AGG, LADG Berlin, Grundgesetz)
- Anonymisierte Analytics (optional)

## Setup
1. `pip install -r requirements.txt`
2. `.env` mit `OPENAI_API_KEY=...` anlegen
3. Start:
   - CLI: `python -m app.main`
   - Streamlit: `streamlit run app/streamlit_app.py`


_______

Antidiskriminierungs-Beratung · KI-gestützter Erstkontakt & rechtliche Orientierung

Dieses Projekt ist eine KI-gestützte, empathische Beratungshilfe für Menschen, die Diskriminierung erlebt haben – oder sich für Betroffene informieren möchten.
Die Anwendung bietet einen dialogischen Chat-Erstkontakt, der Erfahrungen behutsam aufnimmt, strukturiert einordnet und bei Bedarf eine niedrigschwellige rechtliche Orientierung ermöglicht.

Technisch kombiniert das Projekt LangChain, Retrieval-Augmented Generation (RAG) und Streamlit, um rechtliche Inhalte (AGG, LADG Berlin, Grundgesetz) quellenbasiert und kontextsensitiv auszuspielen – ohne Rechtsberatung zu ersetzen.

Zentrale Funktionen:

empathische Erste-Hilfe-Beratung nach Diskriminierungserfahrungen

automatische Kontext- und Diskriminierungsanalyse (inkl. Intersektionalität)

differenzierte Einordnung von Rassismus- und Diskriminierungsformen

rechtliche Orientierung per RAG (AGG, LADG, GG) nur auf expliziten Klick

barrierearmes, chatbasiertes UI mit Fokus auf Sicherheit und Transparenz

anonymisierte Analytics für Forschungs- und Auswertungszwecke

Das Projekt positioniert sich bewusst an der Schnittstelle von KI, Ethik, Antidiskriminierung und gesellschaftlicher Verantwortung und zeigt, wie technische Systeme sensibel, erklärbar und nutzer*innenzentriert gestaltet werden können.