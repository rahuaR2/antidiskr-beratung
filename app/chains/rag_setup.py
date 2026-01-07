import os
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings

VECTORSTORE_PATH = "data/vectorstore_laws"

# WICHTIG: du hast geschrieben "data/law/GG.txt".
# In deinem Projekt heißt der Ordner bisher "data/laws/".
# Ich nutze hier konsistent "data/laws/GG.txt".
# -> Bitte stelle sicher, dass GG.txt wirklich unter: data/laws/GG.txt liegt.
# Wenn du ihn unter data/law/ hast, ändere unten GG_PATH entsprechend.

AGG_PATH = "data/laws/AGG.txt"
LADG_PATH = "data/laws/LADG.txt"
GG_PATH = "data/laws/GG.txt"


def build_or_load_vectorstore():
    embeddings = OpenAIEmbeddings()

    # Wenn vorhanden: laden
    if os.path.exists(VECTORSTORE_PATH):
        return FAISS.load_local(
            VECTORSTORE_PATH,
            embeddings,
            allow_dangerous_deserialization=True
        )

    docs = []

    # --- AGG ---
    agg_loader = TextLoader(AGG_PATH, encoding="utf-8")
    agg_docs = agg_loader.load()
    for d in agg_docs:
        d.metadata["law"] = "AGG"
        d.metadata["source"] = os.path.basename(AGG_PATH)
    docs.extend(agg_docs)

    # --- LADG ---
    ladg_loader = TextLoader(LADG_PATH, encoding="utf-8")
    ladg_docs = ladg_loader.load()
    for d in ladg_docs:
        d.metadata["law"] = "LADG"
        d.metadata["source"] = os.path.basename(LADG_PATH)
    docs.extend(ladg_docs)

    # --- Grundgesetz (GG) ---
    gg_loader = TextLoader(GG_PATH, encoding="utf-8")
    gg_docs = gg_loader.load()
    for d in gg_docs:
        d.metadata["law"] = "GG"
        d.metadata["source"] = os.path.basename(GG_PATH)
    docs.extend(gg_docs)

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=900,
        chunk_overlap=150
    )
    splits = splitter.split_documents(docs)

    vectorstore = FAISS.from_documents(splits, embeddings)
    vectorstore.save_local(VECTORSTORE_PATH)

    return vectorstore
